import json       
import requests    
from django.http import HttpResponse, JsonResponse  # Required for your return statements
from django.template import loader
from django.shortcuts import render, redirect
from .models import Post
from django.contrib.auth.decorators import login_required
from .models import Profile

def index(request):
    allposts = Post.objects.all()
    template = loader.get_template("articles/index.html")
    context = {"allposts": allposts}
    return HttpResponse(template.render(context, request))

@login_required
def upvote(request, postId):
    if request.method == "POST":
        post = Post.objects.get(id=postId)
        post.upVotes += 1
        post.save()
    return redirect('detail', postId=postId)

def detail(request, postId):
    post = Post.objects.get(id=postId)
    template = loader.get_template("articles/post.html")
    context = {"post": post}
    return HttpResponse(template.render(context, request))

@login_required
def generate_ai_content(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            title = data.get('title')

            api_url = "https://text.pollinations.ai/"
            headers = {
                "Authorization": "Bearer sk_Arny5bA9VcfzgNBQGJjwcGdwJkuVNfc8",
                "Content-Type": "application/json"
            }

            payload = {
                "messages": [
                    {"role": "system", "content": "You are an award-winning editorial writer for The New York Times. Write only the body of the article."},
                    {"role": "user", "content": f"Write an editorial based on: {title}"}
                ],
                "model": "openai"
            }

            response = requests.post(api_url, json=payload, headers=headers, timeout=30)
            
            
            ai_output = response.text.strip()
            
            if ai_output.startswith('{'):
                try:
                    json_data = response.json()
                    ai_output = json_data.get('content') or json_data.get('choices')[0]['message']['content']
                except:
                    pass 
            
            return JsonResponse({"content": ai_output})

        except Exception as e:
            print(f"AI Error: {e}")
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)

@login_required
def createpost(request):
    if request.method == "POST":
        title = request.POST.get('postTitle')
        content = request.POST.get('postContent')
        # Attach the logged-in user as the author
        new_post = Post(
            postTitle=title, 
            postContent=content, 
            upVotes=0, 
            author=request.user
        )
        new_post.save()
        return redirect('index')

    return render(request, "articles/createpost.html")
@login_required
def onboarding(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == "POST":
        profile.bio = request.POST.get('bio')
        profile.location = request.POST.get('location')
        if 'photo' in request.FILES:
            profile.profile_photo = request.FILES['photo']
        profile.save()
        return redirect('index')

    return render(request, "articles/onboarding.html")