from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Product
from .forms import ProductForm



@login_required
def add_product_view(request):

    if request.method == "POST":

        form = ProductForm(
            request.POST,
            request.FILES
        )
        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user
            product.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(
        request,
        'products/add_product.html',
        {
            'form': form,
            'title': 'Add Product'
        }
    )

@login_required
def product_list_view(request):
    # Show only logged-in user's products
    products = Product.objects.all()
    # Search
    search = request.GET.get('search', '')
    if search:
        products = products.filter(
            Q(product_name__icontains=search) |
            Q(category__icontains=search)
        )

    # Category Filter
    category = request.GET.get('category', '')
    if category:
        products = products.filter(category=category)
    # Unique Categories
    categories = Product.objects.filter(
        created_by=request.user
    ).values_list(
        'category',
        flat=True
    ).distinct()

    # Pagination
    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    return render(
        request,
        'products/product_list.html',
        {
            'products': products,
            'categories': categories,
            'search': search,
            'selected_category': category,
        }
    )


@login_required
def product_detail_view(request, id):
    product = get_object_or_404(
        Product,
        id=id,
        
    )
    return render(
        request,
        'products/product_detail.html',
        {'product': product}
    )


@login_required
def update_product_view(request, id):
    product = get_object_or_404(
        Product,
        id=id,
    )
    if request.method == "POST":
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(
            instance=product
        )
    return render(
        request,
        'products/add_product.html',
        {
            'form': form,
            'title': 'Update Product'
        }
    )

@login_required
def delete_product_view(request, id):
    product = get_object_or_404(
        Product,
        id=id,
        created_by=request.user
    )
    product.delete()
    return redirect('product_list')