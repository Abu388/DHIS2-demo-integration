from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .dhis2_service import create_patient_in_dhis2
from .dhis2_fetch import fetch_all_patients

@api_view(['POST'])
def register_patient(request):
    data = request.data
    
    required_fields = ['full_name', 'age', 'phone', 'symptoms', 'diagnosis']
    for field in required_fields:
        if field not in data:
            return Response({"error": f"Missing {field}"}, status=400)
    
    result = create_patient_in_dhis2(data)
    if "error" in result:
        return Response(result, status=500)
    return Response(result, status=201)




@api_view(['GET'])
def get_patients(request):
    result = fetch_all_patients()
    if "error" in result:
        return Response(result, status=500)
    return Response(result, status=200)