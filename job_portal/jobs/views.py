from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404


from django import forms
from .models import Jobs,Application
from .forms import ApplicationForm


@login_required(login_url='/auth/login')
def jobDetails(request):
    try:
        if request.method == 'POST':
            search_data = request.POST['search']
            jobs = Jobs.objects.filter(title__contains=search_data)

        if request.method == 'GET':
            jobs = Jobs.objects.filter(closing_date__gte=timezone.now())

    except Exception as e:
        messages.error(request,f'Something went wrong. Please try again later : {str(e)}')
        return redirect('/')

    else:
        paginator = Paginator(jobs, 5)
        page = request.GET.get('page')
        jobs = paginator.get_page(page)
        template = 'jobs/job_details.html'
        context = {'jobs': jobs}
        return render(request, template, context)

def jobApplication(request,pk):
    try:
        already_applied = Application.objects.filter(job_id=pk, user_name=request.user.username)
        if already_applied:
            messages.error(request, 'You have already applied for this job!')
            return redirect('/')

        if request.method == 'POST':
            resume_file = request.FILES.get('resume')
            if not resume_file.name.lower().endswith('.pdf'):
                messages.error(request, "Only PDF files are allowed..!")
                return redirect(f'/application/{pk}')
            form=ApplicationForm(request.POST,request.FILES)
            if form.is_valid():
                application = form.save(commit=False)
                application.job = get_object_or_404(Jobs, id=pk)
                application.user_name =request.user
                application.name = request.user
                application.save()
                messages.success(request,"Apply Job Successfully..!")
                return redirect('/')
        if request.method == 'GET':
            form=ApplicationForm()
            job = Jobs.objects.get(id=pk)
    except Exception as e:
        messages.error(request, f'Something went wrong. Please try again later : {str(e)}')
        return redirect('/')
    else:
        template = 'jobs/job_application.html'
        context = {'job': job,'form':form}
        return render(request, template, context)

def applied_job(request):
    try:
        job_data = Application.objects.filter(user_name=request.user)
    except Exception as e:
        messages.error(request, f'Something went wrong. Please try again later : {str(e)}')
        return redirect('/')
    else:
        template = 'jobs/applied_job.html'
        context = {'job_data': job_data, }
        return render(request, template, context)



def jobUpdate(request,pk):
    try:
        applied=Application.objects.get(id=pk)
        if request.method == 'POST':
            resume_file = request.FILES.get('resume')
            if not resume_file.name.lower().endswith('.pdf'):
                messages.error(request,"Only PDF files are allowed..!")
                return redirect(f'/update/{pk}')
            form=ApplicationForm(request.POST,request.FILES,instance=applied)
            if form.is_valid():
                form.save()
                messages.success(request,"Application Updated Successfully..!")
                return redirect('/applied')
        if request.method == 'GET':
            form=ApplicationForm(instance=applied)
            job = Jobs.objects.get(title=applied.job)
    except Exception as e:
        messages.error(request, f'Something went wrong. Please try again later : {str(e)}')
        return redirect('/applied')
    else:
        template = 'jobs/job_application.html'
        context = {'job': job,'form':form}
        return render(request, template, context)

def jobDelete(request,pk):
    try:
        applied = Application.objects.get(id=pk)
    except Exception as e:
        messages.error(request, f'Something went wrong. Please try again later : {str(e)}')
        return redirect('/applied')
    else:
        applied.delete()
        messages.success(request, "Application Deleted..!")
        return redirect('/applied')







