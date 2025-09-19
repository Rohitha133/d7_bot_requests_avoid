from django.shortcuts import render
from testapp.forms import feedback
# Create your views here.
def fb_view(request):
    form=feedback()
    submitted = False
    name=''
    if request.method == 'POST':
        form = feedback(request.POST)
        if form.is_valid():
            print("Feedback received from: ",form.cleaned_data['name'])
            submitted = True
            name=form.cleaned_data['name']
    return render(request, 'testapp/index.html', {'form': form, 'submitted': submitted,'name':name})
