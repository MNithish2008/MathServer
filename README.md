# Ex.03 Design a Website for Server Side Processing
## Date:

## AIM:
To create a web page to calculate Churn Rate using server-side scripts.

## FORMULA:
Churn Rate = (CustLost / InitCust) * 100
<br> InitCust --> Initial Customers Count
<br> CustLost --> Customers Lost Count

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Create a HTML file to implement form based input and output.

### Step 5:
Create python programs for views and urls to perform server side processing.

### Step 6:
Receive input values from the form using request.POST.get().

### Step 7:
Calculate the Result using the given formula.

### Step 8:
Display the calculated result in the server console.

### Step 9:
Render the result to the HTML template.

### Step 10:
Publish the website in Localhost.

## PROGRAM:
```
vbuy.html
<html>
<head>
     <title>CHURN RATE CALCULATOR</title>
</head>
<body>
    <h1 align="center">CHURN RATE CALCULATOR</h1>
    <h2 align="center">M Nithish(26011090)</h2>
     <form method="POST">
    {% csrf_token %}

    <label>Lost customer count:</label>
    <input type="text" name="Customerlost" value="{{culo}}"><br><br>

    <label>InitialCustomer count:</label>
    <input type="text" name="Initialcustomer" value="{{incu}}"><br><br>

    <input type="submit" value="Calculate"><br><br>

    <label>Churn Rate:</label>
    <input type="text" value="{{churnrate}}"><br><br>
</form>
</body>
</html>

views.py
from django.shortcuts import render

def churn_rate(request):
    churnrate = 0
    incu = 0
    culo = 0

    if request.method == 'POST':
        incu = float(request.POST.get('Initialcustomer', 0))
        culo = float(request.POST.get('Customerlost', 0))

        if incu > 0:
            churnrate = (culo / incu) * 100
        else:
            churnrate = 0

        print("Initialcustomer =", incu)
        print("Customerlost =", culo)
        print("Churn rate =", churnrate)

    return render(request, 'vbuy/vbuy.html', {
        'incu': incu,
        'culo': culo,
        'churnrate': round(churnrate, 2)
    })

urls.py

from django.contrib import admin
from django.urls import path
from vbuy import views

urlpatterns = [path('', views.churn_rate, name='churn_rate'),]
```

## OUTPUT - SERVER SIDE:
![alt text](image.png)

## OUTPUT - WEBPAGE:

![alt text](image-1.png)
## RESULT:
The the web page to calculate Churn Rate using server-side scripts is created successfully.
