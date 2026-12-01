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