from itertools import product
from math import prod
from decimal import Decimal

from store.models import Product


class Cart():
    
    
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('skey')
        if 'skey' not in request.session:
            cart = self.session['skey'] = {}
        self.cart = cart
        
    def add(self, product, qty):
        product_id = str(product.id)
        
        if product_id in self.cart:
            self.cart[product_id]['qty'] = qty
        else:
            self.cart[product_id] = {'price': str(product.price), 'qty': int(qty)}
            
        self.session.modified = True
        
        
    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        
        for product in products:
            cart[str(product.id)]['product'] = product
            #cart[str(product.id)]['category'] = category
            
        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['qty']
            yield item
            
               
    def __len__(self):
        return sum(item['qty'] for item in self.cart.values())
    
    
    def get_total_price(self):
        return sum(Decimal(item['price']) * item['qty'] for item in self.cart.values())
    
    def delete(self, product):
        
        product_id = str(product)
        
        if product_id in self.cart:
            del self.cart[product_id]
            self.session.modified = True
            
    def save(self):
        self.session.modified = True
    
    def update(self, product, qty):
        product_id = str(product)
        qty = qty
        
        if product_id in self.cart:
            self.cart[product_id]['qty'] = qty
            
        self.session.modified = True