from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *
from django.contrib import messages
import requests
import wikipedia
from youtubesearchpython import VideosSearch

@login_required
def home(request):
    return render(request, 'dashboard/home.html')

@login_required
def notes(request):
    if request.method == "POST":
        form = NotesForm(request.POST)
        if form.is_valid():
            notes = Notes(
                user=request.user,
                title=request.POST['title'],
                description=request.POST['description']
            )
            notes.save()
            messages.success(request,f"Notes Added from {request.user.username} Successfully!")
    else:
        form=NotesForm()
    notes = Notes.objects.filter(user=request.user)
    context = {'notes':notes, 'form':form}
    return render(request,'dashboard/notes.html',context)

@login_required
def delete_note(request,pk=None):
    Notes.objects.get(id=pk).delete()
    return redirect("notes")

@login_required
def homework(request):
    if request.method == "POST":
        form = HomeworkForm(request.POST)
        if form.is_valid():
            try:
                finished = request.POST['is_finished']
                if finished == 'on':
                    finished = True
                else:
                    finished = False
            except:
                finished = False
            homeworks = Homework(
                user = request.user,
                subject = request.POST['subject'],
                title = request.POST['title'],
                description = request.POST['description'],
                due = request.POST['due'],
                is_finished = finished
            )
            homeworks.save()
            messages.success(request,f'Homework Added from {request.user.username}!!')
    else:
        form = HomeworkForm()
    homework = Homework.objects.filter(user=request.user)
    if len(homework) == 0:
        homework_done = True
    else:
        homework_done = False
    context = {'homeworks':homework, 'homeworks_done':homework_done, 'form':form}
    return render(request,'dashboard/homework.html',context)

@login_required
def update_homework(request,pk=None):
    homework = Homework.objects.get(id=pk)
    if homework.is_finished == True:
        homework.is_finished = False
    else:
        homework.is_finished = True
    homework.save()
    return redirect('homework')

@login_required
def delete_homework(request,pk=None):
    Homework.objects.get(id=pk).delete()
    return redirect("homework")

@login_required 
def todo(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            try:
                finished = request.POST["is_finished"]
                if finished == 'on':
                    finished = True
                else:
                    finished = False
            except:
                finished = False
            todos = Todo(
                user = request.user,
                title = request.POST['title'],
                is_finished = finished
            )
            todos.save()
            messages.success(request,f"Todo Added from {request.user.username}!!")
    else:
        form = TodoForm()
    todo = Todo.objects.filter(user=request.user)
    if len(todo) == 0:
        todos_done = True
    else:
        todos_done = False
    context = {
        'form' : form,
        'todos' : todo,
        'todos_done' : todos_done
    }
    return render(request,'dashboard/todo.html',context)

@login_required
def update_todo(request,pk=None):
    todo = Todo.objects.get(id=pk)
    if todo.is_finished == True:
        todo.is_finished = False
    else:
        todo.is_finished = True
    todo.save()
    return redirect('todo')

@login_required
def delete_todo(request,pk=None):
    Todo.objects.get(id=pk).delete()
    return redirect("todo")

@login_required
def dictionary(request):
    if request.method == "POST":
        form = DictionaryForm(request.POST)
        if form.is_valid():
            text = request.POST.get('word', '')
            url = "https://api.dictionaryapi.dev/api/v2/entries/en/"+text
            try:
                response = requests.get(url)
                answer = response.json()
                phonetics = answer[0]['phonetics'][0]['text'] if answer[0]['phonetics'] else ''
                audio = answer[0]['phonetics'][0]['audio'] if answer[0]['phonetics'] else ''
                definition = answer[0]['meanings'][0]['definitions'][0]['definition']
                example = answer[0]['meanings'][0]['definitions'][0].get('example', '')
                synonyms = answer[0]['meanings'][0]['definitions'][0].get('synonyms', [])
                context = {
                    'form': form,
                    'input': text,
                    'phonetics': phonetics,
                    'audio': audio,
                    'definition': definition,
                    'example': example,
                    'synonyms': synonyms
                }
            except:
                context = {
                    'form': form,
                    'input': text,
                    'error': 'No result found for the requested word.'
                }
            return render(request, 'dashboard/dictionary.html', context)
    else:
        form = DictionaryForm()
        context = {'form': form}
    return render(request, 'dashboard/dictionary.html', context)

@login_required
def wiki(request):
    if request.method == 'POST':
        text = request.POST.get('topic')
        form = WikiSearchForm(request.POST)
        try:
            search = wikipedia.page(text)
            context = {
                'form': form,
                'title': search.title,
                'link': search.url,
                'details': search.summary
            }
        except:
            context = {
                'form': form,
                'error': 'No results found. Please try a different search term.'
            }
        return render(request, 'dashboard/wikipedia.html', context)
    else:
        form = WikiSearchForm()
        context = {'form': form}
    return render(request, 'dashboard/wikipedia.html', context)

@login_required
def youtube(request):
    if request.method == "POST":
        form = YouTubeSearchForm(request.POST)
        search_query = request.POST.get('search_query')
        
        try:
            videosSearch = VideosSearch(search_query, limit=10)
            result = videosSearch.result()
            
            results = []
            for item in result['result']:
                results.append({
                    'title': item['title'],
                    'link': item['link'],
                    'thumbnail': item['thumbnails'][0]['url'],
                    'channel': item['channel']['name'],
                    'duration': item['duration'],
                    'views': item.get('viewCount', {}).get('short', 'N/A'),
                    'published': item['publishedTime']
                })
            
            context = {
                'form': form,
                'results': results
            }
        except Exception as e:
            context = {
                'form': form,
                'error': str(e)
            }
    else:
        form = YouTubeSearchForm()
        context = {'form': form}
    
    return render(request, 'dashboard/youtube.html', context)