from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Resource

@login_required
def resource_hub(request):
    """
    Main Resource Hub listing with category and type filtering.
    """
    resources = Resource.objects.all().order_by('-created_at')
    
    res_type = request.GET.get('type', '').strip()
    category = request.GET.get('category', '').strip()

    if res_type:
        resources = resources.filter(resource_type=res_type)
    if category:
        resources = resources.filter(category=category)

    context = {
        'resources': resources,
        'selected_type': res_type,
        'selected_category': category,
    }
    return render(request, 'resources/hub.html', context)


@login_required
def toggle_upvote(request, resource_id):
    """
    HTMX Endpoint: Upvote / Un-upvote a resource.
    """
    resource = get_object_or_404(Resource, id=resource_id)
    if resource.upvotes.filter(id=request.user.id).exists():
        resource.upvotes.remove(request.user)
    else:
        resource.upvotes.add(request.user)

    context = {'resource': resource, 'user': request.user}
    return render(request, 'resources/partials/upvote_button.html', context)


@login_required
def share_resource(request):
    """
    Form view to share new resources.
    """
    if request.method == 'POST':
     
        title = request.POST.get('title')
        resource_type = request.POST.get('resource_type')
        category = request.POST.get('category')
        upload_file = request.FILES.get('file')
        description = request.POST.get('description')
        resource_url = request.POST.get('resource_url')

        if title:
            Resource.objects.create(
                posted_by=request.user,
                title=title,
                resource_type=resource_type,
                category=category,
                file=upload_file,
                description=description,
                resource_url=resource_url
            )
            return redirect('resource_hub')
   
    

    return render(request, 'resources/share.html')