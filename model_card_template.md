# Model Card

For additional information see the Model Card paper: https://arxiv.org/pdf/1810.03993.pdf

## Model Details

Type: Random Forest ensemble method
Parameters: n_estimators=100, default options
Version: 1.0.0

## Intended Use

Predict from census data which individuals have incomes greater than $50k per year.

## Training Data

80% of the dataset, split on random seed 0.

## Evaluation Data

Remaining 20% of the data from above split.

## Metrics

Overall:
Precision: 0.7251 | Recall: 0.6219 | F1: 0.6696

Slice validation:
Model tested poorly for predictions on occupation: Other-service, relationship: Own-child / Unmarried, 
and on slices with fewer than ~300 data points.

## Ethical Considerations

None outstanding.

## Caveats and Recommendations

Collect more data on the slices noted above and retrain the model before using it to predict on them.