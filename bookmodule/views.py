from django.shortcuts import render

# Step 1: دالة توفير البيانات
def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765, 'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]

# Step 2: معالجة الفورم والفلترة
def search_view(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        
        # نأتي بالقائمة الأصلية
        books = __getBooksList()
        newBooks = []
        
        # منطق الفلترة المذكور في الصورة
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): 
                contained = True
            if not contained and isAuthor and string in item['author'].lower(): 
                contained = True
            
            if contained: 
                newBooks.append(item)
        
        # نرسل النتائج لملف bookList.html كما هو مطلوب في الخطوة 3
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})
    
    # في حالة الدخول العادي للصفحة
    return render(request, 'bookmodule/search.html')

def index(request):
    return render(request, 'bookmodule/index.html')