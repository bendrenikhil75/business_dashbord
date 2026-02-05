from django.shortcuts import render
from .models import BusinessRecord
from django.db.models import Sum, Avg, Max, Min, Value, FloatField
from django.db.models.functions import Coalesce
from datetime import date

def dashboard(request):
    records = BusinessRecord.objects.all().delete()

    # Insert sample real-life data (only first time)
    if BusinessRecord.objects.count() == 0:
        BusinessRecord.objects.create(category="Laptop Sales", numeric_value=5000, date=date.today())
        BusinessRecord.objects.create(category="Mobile Sales", numeric_value=7000, date=date.today())
        BusinessRecord.objects.create(category="Accessories Sales", numeric_value=9000, date=date.today())

    # UPDATE operation
    if request.method == "POST":
        record_id = request.POST.get('record_id')
        new_value = request.POST.get('new_value')

        record = BusinessRecord.objects.get(id=record_id)
        record.numeric_value = float(new_value)
        record.save()

    # FILTER operation
    category_filter = request.GET.get('category')
    records = BusinessRecord.objects.all()
    if category_filter:
        records = records.filter(category=category_filter)

    # ANALYTICS (safe)
    total = records.aggregate(
        total=Coalesce(Sum('numeric_value'), Value(0), output_field=FloatField())
    )['total']

    avg = records.aggregate(
        avg=Coalesce(Avg('numeric_value'), Value(0), output_field=FloatField())
    )['avg']

    max_val = records.aggregate(
        max=Coalesce(Max('numeric_value'), Value(0), output_field=FloatField())
    )['max']

    min_val = records.aggregate(
        min=Coalesce(Min('numeric_value'), Value(0), output_field=FloatField())
    )['min']

    return render(request, 'analytics_app/dashboard.html', {
        'records': records,
        'total': total,
        'avg': avg,
        'max': max_val,
        'min': min_val,
    })