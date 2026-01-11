from itertools import product
from unicodedata import category
from django.shortcuts import render, get_object_or_404
# Create your views here.
from .models import Category, Product
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans

def all_products(request):
    products = Product.objects.all()
    rann = Product.objects.all().order_by('?')[:2]
    return render(request, 'store/home.html', {'products' : products, 'rann':rann})

def categories(request):
    return{
        'categories': Category.objects.all()
    }
    
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    categ = product.category
    rec_pro = Product.objects.filter(category=categ).all()[:4]
    print(rec_pro)
    print(categ)
    return render(request, 'store/products/detail.html', {'product':product,'recc':rec_pro})

def category_list(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category)
    return render(request, 'store/products/category.html', {'category':category, 'products':products})


def recommend_products(product):
    # get all products in the same category as the input product
    category_products = Product.objects.filter(category=category)
    descriptions = [p.description for p in category_products]
    # initialize a new TfidfVectorizer object
    vectorizer = TfidfVectorizer()
    # fit and transform the descriptions
    tfidf_matrix = vectorizer.fit_transform(descriptions)
    # calculate the cosine similarity between the input product and all other products in the same category
    cosine_similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix).flatten()
    # get the indices of the recommended products (excluding the input product)
    related_indices = cosine_similarities.argsort()[::-1][1:]

    kmeans = KMeans(n_clusters = 10, init = 'k-means++')
    y_kmeans = kmeans.fit_predict(tfidf_matrix)
    # return a list of recommended products
    return [category_products[i] for i in related_indices]

def rec_product_detail(request, product_id):
    # get the product with the given ID
    producte = Product.objects.get(id=product_id)
    # get a list of recommended products based on the input product's category
    recommended_products = recommend_products(producte)
    # render the product detail template with the product and recommended products as context
    context = {
        'product': producte,
        'recommended_products': recommended_products,
    }
    return render(request, 'store/home.html', context)

def recommende_products(request):
    # get all products in the same category as the input product
    recpp = Product.objects.all().order_by('?')[:2]
    context = {
        'recp': recpp,
    }
    return render(request, 'store/home.html', context)