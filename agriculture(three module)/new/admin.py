from django.contrib import admin
from .models import *

from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle

def export_to_pdf(modeladmin, request, queryset):
   # Create a new PDF
   response = HttpResponse(content_type='application/pdf')
   response['Content-Disposition'] = 'attachment; filename="report.pdf"'

   # Generate the report using ReportLab
   doc = SimpleDocTemplate(response, pagesize=letter)

   elements = []

   # Define the style for the table
   style = TableStyle([
       ('BACKGROUND', (0,0), (-1,0), colors.skyblue),
       ('TEXTCOLOR', (0,0), (-1,0), colors.black),
       ('ALIGN', (0,0), (-1,-1), 'CENTER'),
       ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
       ('FONTSIZE', (0,0), (-1,0), 10),
       ('BOTTOMPADDING', (0,0), (-1,0), 12),
       ('BACKGROUND', (0,1), (-1,-1), colors.whitesmoke),
       ('GRID', (0,0), (-1,-1), 1, colors.black),
   ])

   # Create the table headers
   headers = ['totalAmount', 'user', 'Address','order_status','Payment_status','Date_time']

   # Create the table data
   data = []
   for obj in queryset:
       data.append([obj.totalAmount, obj.user, obj.Address, obj.order_status, obj.Payment_status ,obj.Date_time])

   # Create the table
   t = Table([headers] + data, style=style)

   # Add the table to the elements array
   elements.append(t)

   # Build the PDF document
   doc.build(elements)

   return response

export_to_pdf.short_description = "Export to PDF"




class showorder(admin.ModelAdmin):
   list_display = ['U_id','tamount','payment','datetime']
   list_filter = ['datetime']


# Register your models with the admin site

@admin.register(Login)
class LoginAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'password', 'phone', "role", "status")
    search_fields = ('name', 'email')

@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'state')

@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'state')

@admin.register(UserDetail)
class UserDetailAdmin(admin.ModelAdmin):
    list_display = ('user', 'dob', 'address', 'customer_photos')
    search_fields = ('user__name', 'address')

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('cateName',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('Seller', 'name', 'Cate', 'price', 'timestamp', 'pic')

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('product', 'productPhoto')

@admin.register(productCart)
class ProductCartAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'Price', 'Quantity', 'Order_status', 'timeStamp','status_product')

@admin.register(product_order)
class ProductOrderAdmin(admin.ModelAdmin):
    list_display = ('totalAmount', 'user', 'Address', 'order_status', 'Payment_status', 'Date_time')
    actions = [export_to_pdf]

@admin.register(ecommercePayment)
class EcommercePaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'order_id', 'amount', 'payment_method', 'transaction_id', 'payment_status', 'timestamp')

@admin.register(CardDetail)
class CardDetailAdmin(admin.ModelAdmin):
    list_display = ('name', 'card_number', 'card_cvv', 'exp_date', 'card_balance')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'order_id', 'ratings', 'comment', 'timestamp')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'message', 'timestamp')

@admin.register(Complaint)
class complain_table(admin.ModelAdmin):
    list_display = ['user', 'order_id', 'subject', 'description', 'timestamp']