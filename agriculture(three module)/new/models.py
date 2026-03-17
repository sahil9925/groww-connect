from django.db import models
from django.utils.safestring import mark_safe

class Login(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100, default="admin@123")
    phone = models.CharField(max_length=20, null=True, blank=True)
    ROLE = (
        ("Seller", "Seller"),
        ("User", "User"),
    )
    role = models.CharField(max_length=10, choices=ROLE, default='')
    STATUS = (
        ("0", "unapproved"),
        ("1", "approved")
    )
    status = models.CharField(max_length=10, choices=STATUS, default='')

    def __str__(self):
        return self.name

class State(models.Model):
    name = models.CharField(max_length=25)

    def __str__(self):
        return self.name

class City(models.Model):
    name = models.CharField(max_length=25)
    state = models.ForeignKey(State, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Area(models.Model):
    name = models.CharField(max_length=25)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    state = models.ForeignKey(State, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class UserDetail(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    dob = models.DateField()
    address = models.CharField(max_length=128)
    profile = models.ImageField(upload_to="photos/", default="mydp.jpeg")
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    state = models.ForeignKey(State, on_delete=models.CASCADE)

    def customer_photos(self):
        if self.profile:
            return mark_safe('<img src="{}" width="100"/>'.format(self.profile.url))
        else:
            return "No profile image"

    def __str__(self):
        return self.user.name

class ProductCategory(models.Model):
    cateName = models.CharField(max_length=25)

    def __str__(self):
        return self.cateName

class Product(models.Model):
    Seller = models.ForeignKey('Login', on_delete=models.CASCADE, limit_choices_to={'role': 'Seller'}, default='')
    Cate = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, default="")
    name = models.CharField(max_length=25)
    desc = models.TextField()
    price = models.IntegerField()
    timestamp = models.DateTimeField(auto_now=True)
    image1 = models.ImageField(upload_to='product_images/', blank=True, default='')

    def pic(self):
        return mark_safe('<img src = "{}" width = "100">'.format(self.image1.url))
    pic.allow_tags = True

    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)

    def productPhoto(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.image.url))

    def __str__(self):
        return f"{self.product.name} - Image {self.id}"

class productCart(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    Price = models.IntegerField(default=100)
    Quantity = models.IntegerField()
    Order_id = models.IntegerField(default=0)
    Order_status = models.IntegerField(default=0)
    timeStamp = models.DateTimeField(auto_now=True, editable=False)
    status_product = models.CharField(max_length=30, default='Pending', choices=[('Accepted', 'Accepted'), ('Rejected', 'Rejected'), ('Pending', 'Pending')])


    def __str__(self):
        return f"{self.user.name} - {self.product.name}"

class product_order(models.Model):
    totalAmount = models.IntegerField(default=0)
    user = models.ForeignKey(Login,on_delete=models.CASCADE)
    Address = models.TextField()
    order_status = models.CharField(max_length=50, choices=(('Pending', 'Pending'), ('Placed', 'Placed')))
    Payment_status = models.CharField(max_length=30)
    Date_time = models.DateTimeField(auto_now=True, editable=False)

    @classmethod
    def total_orders(cls):
        return cls.objects.count()

    def __str__(self):
        return f"Order ID: {self.id} - User: {self.user.name} - Status: {self.order_status} - Total : {self.totalAmount}"

class ecommercePayment(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    order_id = models.ForeignKey(product_order, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50, choices=[('online', 'Online'), ('offline', 'Offline'),])
    transaction_id = models.CharField(max_length=255, blank=True, null=True)
    payment_status = models.CharField(max_length=30, choices=[('failed', 'Failed'), ('pending', 'Pending') ,('complete', 'Complete'),], default='pending')
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment - Order ID: {self.order_id}, User: {self.user.name}, Amount: {self.amount}, Status: {self.payment_status}"

class CardDetail(models.Model):
    name = models.CharField(max_length=50)
    card_number = models.CharField(max_length=50)
    card_cvv = models.CharField(max_length=50)
    exp_date = models.CharField(max_length=50)
    card_balance = models.IntegerField(default=1000000)

    def __str__(self):
        return self.card_number

class Feedback(models.Model):
    user = models.ForeignKey('Login', on_delete=models.CASCADE, default="")
    order_id = models.ForeignKey('product_order', on_delete=models.CASCADE, null=True, blank=True, default='')
    ratings = models.IntegerField()
    comment = models.CharField(max_length=300, default="")
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Feedback from {self.user.name}"

class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=11)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Complaint(models.Model):
    user = models.ForeignKey('Login', on_delete=models.CASCADE)
    order_id = models.ForeignKey('product_order', on_delete=models.CASCADE, null=True, blank=True)
    subject = models.CharField(max_length=255)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Complaint from {self.user.name} - {self.subject}"