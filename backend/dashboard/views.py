from django.shortcuts import render
from django.contrib import messages

def dashboard_view(request):
    """Display user's reports dashboard"""
    
    reports = request.session.get('reports', [])
    
    
    reports.reverse()
    
   
    status_colors = {
        'Logged': 'secondary',
        'Assigned': 'info',
        'In Progress': 'warning',
        'Resolved': 'success'
    }
    
   
    type_icons = {
        'Bin Overflow': '🗑️',
        'Illegal Dumping': '🚯',
        'Missed Collection': '🚛'
    }
    
    context = {
        'reports': reports,
        'status_colors': status_colors,
        'type_icons': type_icons,
        'total_reports': len(reports)
    }
    
    return render(request, 'dashboard/dashboard.html', context)