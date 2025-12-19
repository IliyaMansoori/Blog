from django.db import models
from django.utils import timezone

class Author(models.Model) :
    name = models.CharField(max_length = 50)
    
    def __str__(self):
        return self.name
    
class BlogPost(models.Model) :
    title = models.CharField(max_length = 250)
    body = models.TextField()
    author = models.ForeignKey(Author , on_delete = models.CASCADE)
    date_created = models.DateTimeField(auto_now_add = True)
    
    def __str__(self):
        return self.title
    
    def copy(self) :
        new_post = BlogPost.objects.create(title = self.title , 
                                           body = self.body ,
                                           author = self.author ,
                                           date_created = timezone.now()
                                           )
        comments = Comment.objects.filter(blog_post = self)
        for comment in comments :
            Comment.objects.create(blog_post = new_post ,
                                   text = comment.text
                                    )
        return new_post.id
    
class Comment(models.Model) :
    blog_post = models.ForeignKey(BlogPost , on_delete = models.CASCADE)
    text = models.CharField(max_length = 500)
    
    def __str__(self):
        return self.text[:30]
    
    


