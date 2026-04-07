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
                    {"role": "system", "content": "You are a New York Times editorial writer. Write ONLY the article body text. No JSON, no titles."},
                    {"role": "user", "content": f"Write an editorial based on: {title}"}
                ],
                "model": "openai"
            }

            response = requests.post(api_url, json=payload, headers=headers, timeout=30)
            
            # --- ROBUST PARSING START ---
            try:
                # 1. Try to treat it as JSON
                full_response = response.json()
                
                # Navigate the nested dictionary to find the content
                if isinstance(full_response, dict):
                    if 'choices' in full_response:
                        ai_output = full_response['choices'][0]['message']['content']
                    elif 'content' in full_response:
                        ai_output = full_response['content']
                    else:
                        ai_output = str(full_response)
                else:
                    ai_output = str(full_response)

            except (ValueError, json.JSONDecodeError):
                # 2. If it's NOT JSON, it's probably raw text from the API
                ai_output = response.text.strip()

            # Final check: If the AI wrapped its answer in a JSON string manually
            if ai_output.startswith('{') and '"content"' in ai_output:
                try:
                    inner_json = json.loads(ai_output)
                    ai_output = inner_json.get('content', ai_output)
                except:
                    pass

            return JsonResponse({"content": ai_output})

        except Exception as e:
            # Print to your terminal so you can see the EXACT error
            print(f"--- SERVER ERROR LOG --- \n {e}") 
            return JsonResponse({"error": "The editorial desk is currently unavailable."}, status=500)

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