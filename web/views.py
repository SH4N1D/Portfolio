from django.shortcuts import render
# Import both models
from .models import projects_table, certificate_table

def main_view(request):
    # Get the filter type for certificates
    cert_type_filter = request.GET.get('type')

    # Filter certificates
    certificates = certificate_table.objects.all()
    if cert_type_filter in ['COURSE', 'SKILL', 'WORKSHOP']:
        certificates = certificates.filter(certificate_type=cert_type_filter)
    
    # [NEW] Fetch all projects
    projects = projects_table.objects.all()
    
    context = {
        'certificates': certificates,
        'projects': projects,  # [NEW] Add projects to the context
    }
    
    return render(request, 'main.html', context)