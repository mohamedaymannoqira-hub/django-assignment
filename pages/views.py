from django.shortcuts import render

# Create your views here.
def index(request):
    # البيانات التي نريد عرضها في الصفحة
    context = {
        'full_name': ' Mohamad Ayman',
        'student_id': '120222339',
        'address': 'Gaza ، Palestane',
        'email': 'moh@example.com',
        'extra_info': 'I love programming and learning Django!'
    }

    # ربط البيانات بالقالب index.html الموجود داخل Templates/pages
    return render(request, 'pages/index.html', context)
