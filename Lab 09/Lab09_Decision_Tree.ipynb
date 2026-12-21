{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "# CSC 4162 \u00b7 Lab 09: Data Preprocessing (Decision Tree)\n**Project:** Student Expense Tracker 2.0. **Target:** will a student overspend this month?\n**Dataset:** Kaggle Student Spending (`data/raw/student_spending.csv`)",
   "id": "c0"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Setup: keep the original dataset",
   "id": "c1"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nfrom sklearn.model_selection import train_test_split, GridSearchCV\nfrom sklearn.compose import ColumnTransformer\nfrom sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, MinMaxScaler, StandardScaler\nfrom sklearn.tree import DecisionTreeClassifier, plot_tree\nfrom sklearn.metrics import accuracy_score, classification_report\n\ndf = pd.read_csv(\"data/raw/student_spending.csv\")\nraw_df = df.copy()      # never changed\nclean_df = df.copy()    # working copy\nclean_df.head()",
   "id": "c2"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Problem 1: Data cleaning\n### Missing values and duplicates",
   "id": "c3"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "print(\"Missing per column:\\n\", clean_df.isnull().sum())\nprint(\"Missing %:\\n\", clean_df.isnull().mean() * 100)\nprint(\"Duplicate rows:\", clean_df.duplicated().sum())",
   "id": "c4"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "No missing values or duplicates are expected, so nothing is filled or removed.",
   "id": "c5"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "### Column names, categories and data types",
   "id": "c6"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "clean_df.columns = clean_df.columns.str.strip().str.lower().str.replace(\" \", \"_\")\nclean_df = clean_df.drop(columns=[\"unnamed:_0\"], errors=\"ignore\")   # old row index\n\ncat_cols = [\"gender\", \"year_in_school\", \"major\", \"preferred_payment_method\"]\nfor c in cat_cols:\n    clean_df[c] = clean_df[c].str.strip()\n    print(c, sorted(clean_df[c].unique()))\nclean_df.info()",
   "id": "c7"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "Labels are consistent. Money columns and age are already integers, so no type conversion is needed.",
   "id": "c8"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "### Invalid values",
   "id": "c9"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "money = [c for c in clean_df.select_dtypes(\"number\").columns if c != \"age\"]\nprint(\"Negative money values:\", int((clean_df[money] < 0).sum().sum()))\nprint(\"Ages outside 16-40:\", int((~clean_df[\"age\"].between(16, 40)).sum()))",
   "id": "c10"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Problem 2: Outliers (IQR and box plot)",
   "id": "c11"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "cols = [\"monthly_income\", \"financial_aid\"]\nfor c in cols:\n    Q1, Q3 = clean_df[c].quantile([0.25, 0.75])\n    IQR = Q3 - Q1\n    low, high = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR\n    n = ((clean_df[c] < low) | (clean_df[c] > high)).sum()\n    print(f\"{c}: limits {low:.0f} to {high:.0f}, outliers = {n}\")\nclean_df[cols].plot.box(title=\"Income and financial aid (USD)\")\nplt.show()",
   "id": "c12"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "**Decision:** no treatment. There are no outliers, and a Decision Tree splits on thresholds, so it is not very sensitive to extreme input values.",
   "id": "c13"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Problem 3: Feature preparation\n### Feature engineering",
   "id": "c14"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "spend = [\"housing\", \"food\", \"transportation\", \"books_supplies\", \"entertainment\",\n         \"personal_care\", \"technology\", \"health_wellness\", \"miscellaneous\"]\nclean_df[\"total_monthly_spending\"] = clean_df[spend].sum(axis=1)\nclean_df[\"total_available\"] = clean_df[\"monthly_income\"] + clean_df[\"financial_aid\"]\nclean_df[\"overspend\"] = (clean_df[\"total_monthly_spending\"] > clean_df[\"total_available\"]).astype(int)\nclean_df[\"overspend\"].value_counts(normalize=True)",
   "id": "c15"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "### Nominal and ordinal attributes\n* **Ordinal:** `year_in_school` (Freshman < Sophomore < Junior < Senior), so ordinal encoding.\n* **Nominal:** `gender`, `major`, `preferred_payment_method`, so one-hot encoding.\n\n## Problem 4: Split first, then fit (no data leakage)\nSpending columns are left out of `X` because the target is calculated from them.",
   "id": "c16"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "num_cols = [\"monthly_income\", \"financial_aid\", \"age\"]\nnom_cols = [\"gender\", \"major\", \"preferred_payment_method\"]\nX = clean_df[num_cols + [\"year_in_school\"] + nom_cols]\ny = clean_df[\"overspend\"]\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, stratify=y, random_state=42)\n\nencoder = ColumnTransformer([\n    (\"year\", OrdinalEncoder(categories=[[\"Freshman\", \"Sophomore\", \"Junior\", \"Senior\"]]), [\"year_in_school\"]),\n    (\"nom\", OneHotEncoder(handle_unknown=\"ignore\", sparse_output=False), nom_cols),\n], remainder=\"passthrough\", verbose_feature_names_out=False)\nencoder.set_output(transform=\"pandas\")\n\nX_train_ready = encoder.fit_transform(X_train)   # learn from training data only\nX_test_ready = encoder.transform(X_test)\nX_train_ready.head()",
   "id": "c17"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "### Min-Max scaling and standardization (before and after)",
   "id": "c18"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "for scaler in [MinMaxScaler(), StandardScaler()]:\n    scaled = pd.DataFrame(scaler.fit_transform(X_train[num_cols]), columns=num_cols)\n    scaler.transform(X_test[num_cols])     # test data: transform only\n    print(type(scaler).__name__)\n    print(scaled.describe().loc[[\"mean\", \"std\", \"min\", \"max\"]].round(2))\nprint(\"Before scaling\")\nprint(X_train[num_cols].describe().loc[[\"mean\", \"std\", \"min\", \"max\"]].round(2))",
   "id": "c19"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "Shown because the lab asks for it. The **Decision Tree uses unscaled values**: scaling does not change the order of values, and unscaled splits are readable in dollars. No log transform, since trees do not need it.",
   "id": "c20"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Decision Tree check",
   "id": "c21"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "search = GridSearchCV(DecisionTreeClassifier(random_state=42),\n    {\"max_depth\": [2, 3, 4, 5, 6, 8], \"min_samples_leaf\": [1, 5, 10, 20]},\n    cv=5, scoring=\"f1\")\nsearch.fit(X_train_ready, y_train)\ntree = search.best_estimator_\npred = tree.predict(X_test_ready)\n\nprint(\"Best settings:\", search.best_params_)\nprint(\"Baseline accuracy:\", round(max(y_test.mean(), 1 - y_test.mean()), 3))\nprint(\"Tree accuracy:\", round(accuracy_score(y_test, pred), 3))\nprint(classification_report(y_test, pred))\nplt.figure(figsize=(16, 7))\nplot_tree(tree, max_depth=2, feature_names=list(X_train_ready.columns),\n          class_names=[\"OK\", \"Overspend\"], filled=True, fontsize=9)\nplt.show()",
   "id": "c22"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Before and after, and export",
   "id": "c23"
  },
  {
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "outputs": [],
   "source": "print(\"Before:\", raw_df.shape, \" After:\", clean_df.shape)\nclean_df.to_csv(\"preprocessed_student_spending.csv\", index=False)\nX_train_ready.assign(overspend=y_train).to_csv(\"tree_train.csv\", index=False)\nX_test_ready.assign(overspend=y_test).to_csv(\"tree_test.csv\", index=False)",
   "id": "c24"
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "## Preprocessing decision log\n| Issue | Technique and justification |\n|---|---|\n| Missing values | Checked; none found, so no imputation |\n| Duplicate records | Checked; none found, so nothing removed |\n| Inconsistent values | Names lowercased, text trimmed, old index column dropped |\n| Data types | Already correct |\n| Invalid values | No negative money or impossible ages |\n| Outliers | IQR and box plot; none in the model's money inputs |\n| Categorical encoding | Ordinal for year, one-hot for nominal columns |\n| Feature scaling | Demonstrated only; a tree does not need it |\n| Feature transformation | Created total spending, available money and the target |",
   "id": "c25"
  }
 ],
 "metadata": {
  "kernelspec": {
   "name": "python3",
   "display_name": "Python 3",
   "language": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}