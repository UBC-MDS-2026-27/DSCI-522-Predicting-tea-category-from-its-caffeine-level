"""Train and compare tea-category classification models."""

from sklearn.compose import make_column_transformer
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OrdinalEncoder
from sklearn.tree import DecisionTreeClassifier

from scripts.validate_split_data import BODY_CATEGORIES, CAFFEINE_LEVEL_CATEGORIES


class ModelResult:
    """Train, compare, and evaluate tea-category classifiers.

    The class evaluates a most-frequent baseline, a decision tree using
    caffeine level, and a full decision tree using caffeine level and body.

    Parameters
    ----------
    cv : int or cross-validation splitter
        Cross-validation strategy used to score the models.
    scoring : str or callable
        Scorer passed to scikit-learn model-selection functions.
    random_state : int
        Seed used to make stochastic model training reproducible.
    """

    def __init__(self, cv, scoring, random_state):
        """Initialize model settings and ordered categorical encodings."""
        self.cv = cv
        self.scoring = scoring
        self.random_state = random_state
        self.param_grid = {"decisiontreeclassifier__max_depth": list(range(1, 10))}

        self.caffeine_level_order = CAFFEINE_LEVEL_CATEGORIES
        self.body_order = BODY_CATEGORIES

        self.scores = {}
        self.models = {}
        self.best_model_name = None

    def update_best_model(self, name):
        """Record the model with the highest cross-validation score."""
        if (
            self.best_model_name is None
            or self.scores[name]["CV Score"]
            > self.scores[self.best_model_name]["CV Score"]
        ):
            self.best_model_name = name

    def fit_dummy(self, X_train, y_train):
        """Fit a most-frequent baseline classifier and record its scores."""
        dummy = DummyClassifier(strategy="most_frequent")
        dummy.fit(X_train, y_train)

        self.scores["Dummy"] = {
            "Train Score": dummy.score(X_train, y_train),
            "CV Score": cross_val_score(
                dummy,
                X_train,
                y_train,
                cv=self.cv,
                scoring=self.scoring,
            ).mean(),
        }

        self.models["Dummy"] = dummy
        self.update_best_model("Dummy")
        return f"Chosen {dummy.predict(X_train[:1])[0]}."

    def fit_decision_tree(self, X_train, y_train):
        """Fit and tune a decision tree using caffeine level only."""
        caffeine_preprocessor = make_column_transformer(
            (
                OrdinalEncoder(categories=[self.caffeine_level_order]),
                ["caffeine_level"],
            ),
            remainder="drop",
        )

        tree = GridSearchCV(
            make_pipeline(
                caffeine_preprocessor,
                DecisionTreeClassifier(random_state=self.random_state),
            ),
            param_grid=self.param_grid,
            cv=self.cv,
            scoring=self.scoring,
            return_train_score=True,
            n_jobs=-1,
        )
        tree.fit(X_train, y_train)

        self.scores["Caffeine-Only Decision Tree"] = {
            "Train Score": tree.cv_results_["mean_train_score"][tree.best_index_],
            "CV Score": tree.best_score_,
        }

        self.models["Caffeine-Only Decision Tree"] = tree
        self.update_best_model("Caffeine-Only Decision Tree")
        return (
            "Best tree depth: "
            f"{tree.best_params_['decisiontreeclassifier__max_depth']}"
        )

    def fit_full_decision_tree(self, X_train, y_train):
        """Fit and tune a decision tree using all available features."""
        full_preprocessor = make_column_transformer(
            (
                OrdinalEncoder(
                    categories=[self.caffeine_level_order, self.body_order]
                ),
                ["caffeine_level", "body"],
            ),
            remainder="passthrough",
        )

        full_tree = GridSearchCV(
            make_pipeline(
                full_preprocessor,
                DecisionTreeClassifier(random_state=self.random_state),
            ),
            param_grid=self.param_grid,
            cv=self.cv,
            scoring=self.scoring,
            return_train_score=True,
            n_jobs=-1,
        )
        full_tree.fit(X_train, y_train)

        self.scores["Full Decision Tree"] = {
            "Train Score": full_tree.cv_results_["mean_train_score"][
                full_tree.best_index_
            ],
            "CV Score": full_tree.best_score_,
        }

        self.models["Full Decision Tree"] = full_tree
        self.update_best_model("Full Decision Tree")
        return (
            "Best tree depth: "
            f"{full_tree.best_params_['decisiontreeclassifier__max_depth']}"
        )

    def test_best_model(self, X_test, y_test):
        """Evaluate the best fitted model on held-out test data."""
        if self.best_model_name is None:
            return

        test_score = self.models[self.best_model_name].score(X_test, y_test)
        self.scores[self.best_model_name]["Test Score"] = test_score
