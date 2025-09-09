from django import forms
from .models import *

class NotesForm(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'})
        }

class HomeworkForm(forms.ModelForm):
    class Meta:
        model = Homework
        fields = ['subject', 'title', 'description', 'due', 'is_finished']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'due': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'})
        }

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'is_finished']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'})
        }

class WikiSearchForm(forms.ModelForm):
    class Meta:
        model = WikiSearch
        fields = ['topic']
        widgets = {
            'topic': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search Wikipedia'})
        }

class YouTubeSearchForm(forms.Form):
    search_query = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search YouTube...'
        })
    )

class DictionaryForm(forms.ModelForm):
    class Meta:
        model = Dictionary
        fields = ['word']
        widgets = {
            'word': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter a word'})
        }