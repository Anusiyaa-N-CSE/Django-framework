# inventory/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Facility, Asset
import json

# -------------------- Facility Views -------------------- #
@csrf_exempt
def facility_list(request):
    if request.method == 'GET':
        facilities = list(Facility.objects.values())
        return JsonResponse(facilities, safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        facility = Facility.objects.create(
            name=data.get('name'),
            location=data.get('location'),
            manager=data.get('manager')
        )
        return JsonResponse({'id': facility.id, 'message': 'Facility created successfully'})


@csrf_exempt
def facility_detail(request, id):
    try:
        facility = Facility.objects.get(id=id)
    except Facility.DoesNotExist:
        return JsonResponse({'error': 'Facility not found'}, status=404)

    if request.method == 'GET':
        return JsonResponse({
            'id': facility.id,
            'name': facility.name,
            'location': facility.location,
            'manager': facility.manager
        })

    elif request.method == 'PUT':
        data = json.loads(request.body)
        facility.name = data.get('name', facility.name)
        facility.location = data.get('location', facility.location)
        facility.manager = data.get('manager', facility.manager)
        facility.save()
        return JsonResponse({'message': 'Facility updated successfully'})

    elif request.method == 'DELETE':
        facility.delete()
        return JsonResponse({'message': 'Facility deleted successfully'})


# -------------------- Asset Views -------------------- #
@csrf_exempt
def asset_list(request):
    if request.method == 'GET':
        assets = list(Asset.objects.values())
        return JsonResponse(assets, safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        facility_id = data.get('facility_id')

        # Validate facility
        try:
            facility = Facility.objects.get(id=facility_id)
        except Facility.DoesNotExist:
            return JsonResponse({'error': 'Invalid facility_id'}, status=400)

        asset = Asset.objects.create(
            facility=facility,
            name=data.get('name'),
            category=data.get('category'),
            purchase_date=data.get('purchase_date'),
            serial_number=data.get('serial_number'),
            value=data.get('value')
        )
        return JsonResponse({'id': asset.id, 'message': 'Asset created successfully'})
