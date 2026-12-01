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
    <title>Churn Rate Calculator</title>
</head>
<body>

    <h1 align="center">Churn Rate Calculator</h1>
    <h2 align="center">M Nithish(26011090)</h2>

    <form method="POST" action="">
        {% csrf_token %}

        <label>Lost customer count:</label>
        <input type="text" name="Customerlost" value="{{ culo }}">

        <br><br>

        <label>Initial Customer count:</label>
        <input type="text" name="Initialcustomer" value="{{ incu }}">

        <br><br>

        <input type="submit" value="Calculate">

        <br><br>

        <label>Churn Rate:</label>
        <input type="text" value="{{ Churn_Rate }}" readonly>

    </form>

</body>
</html>

views.py
from django.shortcuts import render

def Churn_Rate(request):
    context = {'Churn_Rate': '', 'incu': '', 'culo': ''}

    if request.method == 'POST':
        try:
            incu = float(request.POST.get('Initialcustomer') or 0)
            culo = float(request.POST.get('Customerlost') or 0)
        except ValueError:
            incu = culo = 0

        churn = (culo / incu) * 100 if incu > 0 else 0
        print("Initialcustomer count =", incu)
        print("Customerlost count =", culo)
        print("Churn Rate =", churn)

        context = {'Churn_Rate': round(churn, 2), 'incu': incu, 'culo': culo}

    return render(request, 'vbuy/vbuy.html', context)

urls.py
from django.contrib import admin
from django.urls import path
from vbuy import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Churn_Rate, name='churnrate'),
]
```

## OUTPUT - SERVER SIDE:
![alt text](image.png)

## OUTPUT - WEBPAGE:

![alt text](image-1.png)
## RESULT:
The the web page to calculate Churn Rate using server-side scripts is created successfully.
