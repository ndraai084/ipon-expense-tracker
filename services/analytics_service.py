import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os

def calculate_balance(df):
    income = df[df["type"]=="income"]["amount"].sum()
    expense = df[df["type"]=="expense"]["amount"].sum()
    return income - expense

def calculate_total_income(df):
    return df[df["type"]=="income"]["amount"].sum()

def calculate_total_expense(df):
    return df[df["type"]=="expense"]["amount"].sum()

def generate_category_pie_chart(df, output_path="category_pie.png"):
    try:
        if df.empty or "category" not in df.columns:
            return None
        category_summary = df[df["type"]=="expense"].groupby("category")["amount"].sum()
        plt.figure(figsize=(6,6))
        category_summary.plot(kind="pie", autopct="%1.1f%%", startangle=90,
                              colors=plt.cm.Greens(np.linspace(0.4,0.8,len(category_summary))))
        plt.title("Expenses by Category")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(os.path.join("static","charts",output_path))
        plt.close()
        return output_path
    except Exception as e:
        print("Pie chart error:", e)
        return None

def generate_monthly_trend_chart(df, output_path="monthly_trend.png"):
    try:
        if df.empty or "date" not in df.columns:
            return None
        df = df.copy()
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])
        df["month"] = df["date"].dt.to_period("M")
        monthly_summary = df.groupby(["month","type"])["amount"].sum().unstack().fillna(0)
        plt.figure(figsize=(8,4))
        monthly_summary.plot(kind="bar", stacked=True, color=["#3CB371","#2E8B57"])
        plt.title("Monthly Income vs Expenses")
        plt.ylabel("Amount (₱)")
        plt.xlabel("Month")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join("static","charts",output_path))
        plt.close()
        return output_path
    except Exception as e:
        print("Trend chart error:", e)
        return None
