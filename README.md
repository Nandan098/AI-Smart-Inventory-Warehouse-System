# AI-Smart-Inventory-Warehouse-System

# AI-Driven Smart Inventory & Warehouse Decision System

## Project Overview

This project is an automated inventory and warehouse decision system developed using **n8n, Google Sheets, JavaScript, and Supply Chain Analytics concepts**. The workflow automates inventory monitoring, purchase-order generation, risk analysis, and management reporting.

The system processes inventory data, identifies critical products, generates replenishment recommendations, and sends consolidated inventory alerts automatically.

---

## Problem Statement

Traditional inventory monitoring often requires manual checking of stock levels and purchase requirements, which can lead to:

* Stockouts
* Delayed replenishment
* High manual effort
* Inefficient decision-making

This project automates inventory decision-making and reporting using workflow automation.

---

## Features

### Inventory Analytics

* Reorder Point (ROP) calculation
* Safety Stock logic
* Inventory Days calculation
* Supplier scoring

### Supply Chain Analysis

* ABC inventory classification
* Risk-level identification
* Demand forecasting
* Supplier performance analysis

### Automation Features

* Critical inventory detection
* Automatic purchase-order generation
* Consolidated email notifications
* Google Sheets integration
* KPI dashboard generation
* Management reporting

---

## Workflow Architecture

```text
Schedule Trigger
        ↓
Google Sheets (Inventory Data)
        ↓
KPI Calculation
(Reorder Point, Inventory Days,
Supplier Score)
        ↓
ABC Analysis
        ↓
Risk Analysis
        ↓
IF Decision Logic
       / \
      /   \
 Critical  Healthy
Inventory  Inventory
     ↓         ↓
Purchase   Inventory
Order      Status Update
     ↓         ↓
      ----Merge----
            ↓
Google Sheets Update
            ↓
Critical Inventory Summary Email
            ↓
Management KPI Dashboard
            ↓
Executive Report
```

---

## Tech Stack

* n8n
* Google Sheets
* JavaScript
* Microsoft Excel
* Supply Chain Analytics

---

## Dataset Information

Dataset contains:

* Product Name
* Current Stock
* Daily Demand
* Lead Time
* Safety Stock
* Supplier Information
* Product Price
* Inventory Parameters

---

## Key Metrics Used

1. Reorder Point (ROP)

ROP = (Daily Demand × Lead Time) + Safety Stock

2. Inventory Days

Inventory Days = Current Stock / Daily Demand

3. ABC Classification

* A → High-value inventory
* B → Medium-value inventory
* C → Low-value inventory

4. Risk Analysis

* High Risk
* Medium Risk
* Low Risk

---

## Results

* Processed 400+ inventory records
* Automated critical inventory identification
* Reduced manual monitoring effort
* Generated automated purchase orders
* Consolidated inventory alerts into a single management report
* Created KPI-based warehouse reporting

---

### Workflow

<img width="1340" height="658" alt="Workflow" src="https://github.com/user-attachments/assets/e1bde3c3-7225-43ff-b456-e995e9618ed3" />


### Email Alert

<img width="1538" height="733" alt="gmail" src="https://github.com/user-attachments/assets/1f4b9dbd-4497-44fa-be8d-216a0fdca797" />

### Dashboard

<img width="1552" height="738" alt="Dashboard" src="https://github.com/user-attachments/assets/3580cca9-55ea-4aef-93a6-79b7ef1793d6" />


---

