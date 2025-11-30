# filename: part3_audit/audit_bias.py

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from aif360.datasets import CompasDataset
from aif360.metrics import ClassificationMetric
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

def audit_compas_data():
    """
    Audits the COMPAS dataset for racial bias using AIF360.
    Generates fairness metrics and creates a visualization.
    """
    print("Loading COMPAS dataset...")
    
    # 1. Load the Data
    # 'race' is the protected attribute. 
    # 'Caucasian' is privileged (1), 'African-American' is unprivileged (0).
    dataset_orig = CompasDataset(
        protected_attribute_names=['race'],
        privileged_classes=[['Caucasian']],  
        unprivileged_classes=[['African-American']], 
        features_to_keep=['sex', 'age', 'age_cat', 'race', 'juv_fel_count', 
                          'juv_misd_count', 'juv_other_count', 'priors_count', 
                          'c_charge_degree', 'c_charge_desc', 'two_year_recid']
    )

    # Split into train (70%) and test (30%)
    dataset_train, dataset_test = dataset_orig.split([0.7], shuffle=True)

    # 2. Train a Classifier (Simulating the Risk Score)
    print("Training Logistic Regression model...")
    scale_orig = StandardScaler()
    X_train = scale_orig.fit_transform(dataset_train.features)
    y_train = dataset_train.labels.ravel()

    lmod = LogisticRegression()
    lmod.fit(X_train, y_train)

    # Predict on Test Set
    dataset_classified_test = dataset_test.copy(deepcopy=True)
    X_test = scale_orig.transform(dataset_test.features)
    dataset_classified_test.labels = lmod.predict(X_test).reshape(-1, 1)

    # 3. Analyze Fairness Metrics
    print("Calculating Fairness Metrics...")
    privileged_groups = [{'race': 1}] 
    unprivileged_groups = [{'race': 0}] 

    metric_transf_test = ClassificationMetric(
        dataset_test, 
        dataset_classified_test,
        unprivileged_groups=unprivileged_groups,
        privileged_groups=privileged_groups
    )

    fpr_priv = metric_transf_test.false_positive_rate(privileged=True)
    fpr_unpriv = metric_transf_test.false_positive_rate(privileged=False)
    disp_impact = metric_transf_test.disparate_impact()

    print(f"------------------------------------------------")
    print(f"False Positive Rate (Caucasian):       {fpr_priv:.4f}")
    print(f"False Positive Rate (African-American): {fpr_unpriv:.4f}")
    print(f"Disparate Impact Ratio:                {disp_impact:.4f}")
    print(f"------------------------------------------------")

    # 4. Generate Visualization
    groups = ['Caucasian', 'African-American']
    fpr_scores = [fpr_priv, fpr_unpriv]

    plt.figure(figsize=(10, 6))
    plt.bar(groups, fpr_scores, color=['blue', 'red'], alpha=0.7)
    plt.title('Disparity in False Positive Rates (COMPAS Audit)')
    plt.ylabel('False Positive Rate (Predicted High Risk but did not Recidivate)')
    plt.ylim(0, max(fpr_scores) + 0.1)
    
    # Save the plot
    plt.savefig('bias_visualization.png')
    print("Visualization saved as 'bias_visualization.png'")

if __name__ == "__main__":
    audit_compas_data()