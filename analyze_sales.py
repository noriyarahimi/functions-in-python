def analyze_sales(sales):
    result = {
        "total": sum(sales),
        "average": sum(sales) / len(sales),
        "maximum": max(sales),
        "minimum": min(sales)
    }

    return result


sales = [100, 200, 300, 400, 500]

result = analyze_sales(sales)
print(result)