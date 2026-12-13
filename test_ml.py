import pytest
from pandas import read_csv
from ml.model import compute_model_metrics, train_model
from ml.data import process_data
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelBinarizer, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier

def test_model_metrics():
    """
    Confirm the compute_model_metrics() function is working as expected.
    It should return the known metrics for each example set.
    """
    # Perfect prediction
    y_pred = [1, 1, 1, 1, 1]
    y_true = [1, 1, 1, 1, 1]
    p, r, f = compute_model_metrics(y_true, y_pred)
    assert (p, r, f) == (1.0, 1.0, 1.0)

    # Mixed prediction
    y_pred = [1, 1, 1, 1, 0]
    y_true = [1, 1, 0, 0, 1]
    p, r, f = compute_model_metrics(y_true, y_pred)
    assert (p, round(r,3), round(f,3)) == (0.5, 0.667, 0.571)

@pytest.fixture
def processed_data():
    """
    For the following two tests, duplicates relevant code in train_model.py using
    a small sample file, which contains the first 100 lines of census.csv.
    """
    data = read_csv("./data/census_sample.csv")
    train, test = train_test_split(data, test_size=0.2, random_state=0)

    cat_features = [
        "workclass",
        "education",
        "marital-status",
        "occupation",
        "relationship",
        "race",
        "sex",
        "native-country",
    ]
    
    # use the process_data function provided to process the data.
    X_train, y_train, encoder, lb = process_data(
        X=train,
        categorical_features=cat_features,
        label="salary",
        training=True,
    )

    return X_train, y_train, encoder, lb, test, cat_features


def test_process_data(processed_data):
    """
    Confirm the process_data() function is working as expected.
    
    The function calls should return test and training sets of the expected shape,
    a OneHotEncoder object, and a LabelBinarizer object.
    """
    X_train, y_train, encoder, lb, test, cat_features = processed_data
    
    X_test, y_test, _, _ = process_data(
        X=test,
        categorical_features=cat_features,
        label="salary",
        training=False,
        encoder=encoder,
        lb=lb,
    )

    assert X_train.shape == (80,68)
    assert y_train.shape == (80,)
    assert X_test.shape == (20,68)
    assert y_test.shape == (20,)
    assert isinstance(encoder, OneHotEncoder)
    assert isinstance(lb, LabelBinarizer)


def test_train_model(processed_data):
    """
    Confirm the train_model function is working as expected.

    The function should return a RandomForestClassifier object.
    """
    X_train, y_train, _, _, _, _ = processed_data
    model = train_model(X_train, y_train)

    assert isinstance(model, RandomForestClassifier)
