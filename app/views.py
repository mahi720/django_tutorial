from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Note

def indexView(req):
    # Fetch all notes from the database
    # and pass them to the template
    notes = Note.objects.all()
    return render(req, 'index.html', context={
        'notes': notes
    })
    # return render(req, 'index.html')

def aboutView(req):
    return render(req, 'about.html')

def saveDataView(req):
    print(req.POST)
    title = req.POST.get('title','')
    description = req.POST.get('description','')

    if not title or not description:
        messages.error(req, "Fill all details!")
        return redirect('/')
    
    #Create a new Note object and save it to the database
    note = Note(title=title, description=description)
    note.save()
      
    messages.success(req, "Details saved successfully!")
    return redirect('/')
    # return HttpResponse("details saved!")

# This function is used to delete a note
def deleteView(req,id):
    try:
        note = Note.objects.get(id=id)
        note.delete()
        messages.success(req, "Note deleted successfully!")
    except Note.DoesNotExist:
        messages.error(req, "Note not found!")
    return redirect('/')

# This function is used to update a note
def editView(req,id):
    note = Note.objects.get(id=id)
    if req.method == 'POST':
        title = req.POST.get('title','')
        description = req.POST.get('description','')
        published = req.POST.get('published','')
        published = True if published =='on' else False
        print(published)
        if not title or not description:
            messages.error(req, "Fill all details!")
        # return redirect(f'/edit-note/{id}')
    
        note.title = title
        note.description = description
        note.isPublish = published
        note.save()
        messages.success(req, "Note updated successfully!")
        return redirect('/')
    return render(req, 'edit-page.html', context={
        "note": note
    })
