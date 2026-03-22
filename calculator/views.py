from django.shortcuts import render

# Create your views here.from django.shortcuts import render

def home(request):
    result = None

    if request.method == "POST":
        num1 = request.POST.get('num1')
        num2 = request.POST.get('num2')
        operator = request.POST.get('operator')

        try:
            num1 = float(num1)
            num2 = float(num2)

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                result = num1 / num2
        except:
            result = "Invalid Input"

    return render(request, 'calculator/index.html', {'result': result})
