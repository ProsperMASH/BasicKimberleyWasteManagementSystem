from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
import uuid
import os
from django.conf import settings
from datetime import datetime

def report_view(request):
    """Display the report submission form"""
    return render(request, 'reporting/report.html')

def submit_report(request):
    """Handle report submission"""
    if request.method == 'POST':
       
        report_id = str(uuid.uuid4())[:8].upper()
        
       
        report_type = request.POST.get('report_type')
        description = request.POST.get('description')
        fake_gps = request.POST.get('gps_location', '-28.7419, 24.7719')  
        image = request.FILES.get('image')
        
      
        image_path = None
        if image:
           
            filename = f"{report_id}_{image.name}"
            filepath = os.path.join(settings.MEDIA_ROOT, 'reports', filename)
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            with open(filepath, 'wb+') as destination:
                for chunk in image.chunks():
                    destination.write(chunk)
            image_path = f"/media/reports/{filename}"
        
        
        report_data = {
            'id': report_id,
            'type': report_type,
            'description': description,
            'gps': fake_gps,
            'image': image_path,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'status': 'Logged'
        }
        
        
        if 'reports' not in request.session:
            request.session['reports'] = []
        
        reports = request.session['reports']
        reports.append(report_data)
        request.session['reports'] = reports
        request.session.modified = True
        
        
        messages.success(request, f'Report #{report_id} logged ✓')
        return redirect('report')
    
    return redirect('report')