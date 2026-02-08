from django.shortcuts import render, redirect
from django.contrib import messages
from .models import BankAccountApplication, DetectionLog
from .utils import check_criminal_record
import requests
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse

def index(request):
    return render(request, 'accounts/index.html')

def dashboard(request):
    applications = BankAccountApplication.objects.all().order_by('-created_at')
    logs = DetectionLog.objects.all().order_by('-detected_at')
    return render(request, 'accounts/dashboard.html', {
        'applications': applications,
        'logs': logs
    })

def apply_account(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        nagrita = request.POST.get('nagrita')
        address = request.POST.get('address')
        
        is_criminal = check_criminal_record(name, phone, nagrita, address)
        
        application = BankAccountApplication.objects.create(
            name=name,
            phone=phone,
            nagrita_number=nagrita,
            address=address,
            is_criminal=is_criminal
        )
        
        if is_criminal:
            # Simulate Webhook Call to our own receiver for demonstration
            webhook_url = "http://127.0.0.1:8000/webhook-receiver/"
            payload = {
                "source": "INTERNAL_WEBSITE",
                "identity": {
                    "name": name,
                    "phone": phone,
                    "nagrita": nagrita,
                    "address": address
                }
            }
            try:
                # In a real environment, this would be an external API call
                requests.post(webhook_url, json=payload, timeout=0.1)
            except:
                pass
                
            return render(request, 'accounts/result.html', {'status': 'rejected', 'application': application})
        
        return render(request, 'accounts/result.html', {'status': 'success', 'application': application})
    
    return redirect('index')

@csrf_exempt
def webhook_receiver(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            identity = data.get('identity', {})
            
            # AI Detection via Webhook
            name = identity.get('name', 'Unknown')
            phone = identity.get('phone', '')
            nagrita = identity.get('nagrita', '')
            address = identity.get('address', '')
            
            is_criminal = check_criminal_record(name, phone, nagrita, address)
            
            # Log the webhook event
            DetectionLog.objects.create(
                event_type="INCOMING_DETECTION_REQUEST",
                payload=data,
                is_alert=is_criminal
            )
            
            return JsonResponse({
                "status": "processed",
                "criminal_detected": is_criminal,
                "confidence": "high" if is_criminal else "low"
            })
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
            
    return HttpResponse("SafeBank Webhook Terminal Active")
