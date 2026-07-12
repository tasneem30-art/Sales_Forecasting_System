import streamlit as st
import pandas as pd
st.write("App started successfully")
#import matplotlib.pyplot as plt


sales = pd.read_csv("train.csv", encoding="latin1")

sales["Order Date"] = pd.to_datetime(sales["Order Date"], format="%d/%m/%Y")
sales["Ship Date"] = pd.to_datetime(sales["Ship Date"], format="%d/%m/%Y")

sales["Year"] = sales["Order Date"].dt.year


comparison = pd.read_csv("comparison.csv")
forecast = pd.read_csv("forecast.csv")
anomalies = pd.read_csv("anomalies.csv")
clusters = pd.read_csv("clusters.csv")

page = st.sidebar.selectbox(
    "Select Page",
    [
        "Sales Overview",
        "Forecast Explorer",
        "Anomaly Report",
        "Demand Segments"
    ]
)



if page == "Sales Overview":

    st.title("Sales Overview Dashboard")


    st.subheader("Total Sales by Year")

    yearly_sales = sales.groupby("Year")["Sales"].sum()

    fig, ax = plt.subplots()

    ax.bar(yearly_sales.index.astype(str), yearly_sales.values)

    ax.set_xlabel("Year")
    ax.set_ylabel("Sales")

    st.pyplot(fig)

    st.subheader("Monthly Sales Trend")

    monthly_sales = sales.resample(
        "ME",
        on="Order Date"
    )["Sales"].sum()

    fig, ax = plt.subplots()

    ax.plot(monthly_sales.index, monthly_sales.values)

    ax.set_xlabel("Date")
    ax.set_ylabel("Sales")

    st.pyplot(fig)

  
    region = st.selectbox(
        "Select Region",
        sales["Region"].unique()
    )

    region_data = sales[
        sales["Region"] == region
    ]

    category = st.selectbox(
        "Select Category",
        region_data["Category"].unique()
    )

    final_data = region_data[
        region_data["Category"] == category
    ]

    st.subheader("Filtered Data")

    st.write(final_data)

    st.write("Total Sales :", final_data["Sales"].sum())

elif page == "Forecast Explorer":

    st.title("Forecast Explorer")

    option = st.selectbox(
        "Forecast Type",
        ["Category", "Region"]
    )

    horizon = st.slider(
        "Forecast Horizon (Months)",
        1,
        3,
        3
    )

    st.subheader("Forecast Data")

    st.write(forecast.head(horizon))

    st.subheader("Forecast Chart")

    fig, ax = plt.subplots()

    ax.plot(
        forecast["Date"][:horizon],
        forecast["Forecast Sales"][:horizon],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Forecast Sales")

    st.pyplot(fig)

    st.subheader("Model Performance")

    st.write(comparison[["Model","MAE","RMSE"]])

elif page == "Anomaly Report":

    st.title("Anomaly Report")

 
    st.subheader("Anomaly Data")
    st.dataframe(anomalies)

    anomalies["Order Date"] = pd.to_datetime(anomalies["Order Date"])

    
    st.subheader("Anomaly Chart")

    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        anomalies["Order Date"],
        anomalies["Sales"],
        marker="o",
        color="red"
    )

    ax.set_xlabel("Order Date")
    ax.set_ylabel("Sales")
    ax.set_title("Detected Sales Anomalies")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.subheader("Total Anomalies")
    st.write(len(anomalies))



elif page == "Demand Segments":

    st.title("Demand Segments")

    # Show cluster table
    st.subheader("Cluster Data")

    st.dataframe(clusters)

  

    st.subheader("Cluster Chart")

    fig, ax = plt.subplots(figsize=(8,6))

    ax.scatter(
        clusters["PC1"],
        clusters["PC2"],
        c=clusters["Cluster"],
        s=80
    )

    ax.set_xlabel("PCA1")
    ax.set_ylabel("PCA2")
    ax.set_title("Product Demand Segments")

    st.pyplot(fig)


    st.subheader("Sub-Categories with Cluster")

    st.subheader("Demand Groups")

    st.dataframe(clusters)

    