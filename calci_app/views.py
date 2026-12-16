from django.shortcuts import redirect, render


def _parse_number(raw):
    value = float(raw)
    return int(value) if value.is_integer() else value


def display_calci(request):
    return render(request, "calculator.html")


def display_result(request):
    if request.method != "POST":
        return redirect("calculator")

    try:
        n1 = _parse_number(request.POST.get("num1", "").strip())
        n2 = _parse_number(request.POST.get("num2", "").strip())
    except ValueError:
        return render(
            request,
            "calculator.html",
            {"error": "Please enter valid numbers for both fields."},
        )

    op = request.POST.get("operator", "")
    if op == "ADD":
        res = n1 + n2
    elif op == "SUB":
        res = n1 - n2
    elif op == "MUL":
        res = n1 * n2
    elif op == "DIV":
        if n2 == 0:
            return render(
                request,
                "calculator.html",
                {"error": "Cannot divide by zero."},
            )
        res = n1 / n2
    else:
        return render(
            request,
            "calculator.html",
            {"error": "Unsupported operation selected."},
        )

    return render(request, "result.html", {"Result": res})
