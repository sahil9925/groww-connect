from django.shortcuts import render, redirect,  HttpResponseRedirect
from django.urls import reverse
from .models import *
from django.contrib import messages
# Create your views here.

def checksession(request):
    try:
        uid = request.session['log_id']
        userdata = Login.objects.get(id=uid)
        seller = False
        if userdata.role == "Seller":
            seller =True

        try:
            profiledata = UserDetail.objects.get(user=uid)

        except UserDetail.DoesNotExist:
            profiledata = None

        context = {
            'userdata': userdata,
            'profiledata': profiledata,
            'seller': seller,
        }
        return context
    except:
        pass

def index(request):
    context = checksession(request)
    return render(request, 'index.html', context)

def signup(request):
    if request.method == "POST":
        Name = request.POST.get('name1')
        Email = request.POST.get('email1')
        Password = request.POST.get('password1')
        Phone = request.POST.get('phone1')
        role = request.POST.get("usertype")

        if Login.objects.filter(email=Email).exists():
            messages.error(request, 'This email is already registerd. Please use another email.')
            return redirect('/')
        else:
            insertdata = Login(name=Name, email=Email, password=Password, phone=Phone, role=role, status="0")
            insertdata.save()

            if role == "Seller":
                messages.info(request,
                              'Registration done successfully. Please wait for your profile approval. It will take around 2-3 days.')
            else:
                messages.success(request, 'Data inserted successfully. You can login now.')

            return redirect('/login')
    return render(request, 'signup.html')

def login(request):
    if request.method == "POST":
        Email1 = request.POST['email2']
        Password1 = request.POST['password2']
        try:
            user = Login.objects.get(email=Email1, password=Password1)

        except Login.DoesNotExist:
            user = None

        if user is not None:
            if user.role == "Seller" and user.status == "0":
                print(user.role)
                print(user.status)
                messages.error(request, 'Your Profile is Under Approval Process. This may take upto 3 working days.')
            else:
                request.session['log_id'] = user.id
                request.session.save()
                messages.success(request, 'Login successful...')
                return redirect('/')
        else:
            messages.error(request, 'Invalid Email Id and Password. Please try again.')
            return redirect('/login')
    return render(request, 'login.html')

def logout(request):
    try:
        del request.session['log_id']
        messages.success(request, 'logout successfully')
    except:
        pass
    return render(request, 'index.html')

def forgotpassword(request):
    if request.method == 'POST':
        username = request.POST.get('email2')
        try:
            user = Login.objects.get(email=username)

        except Login.DoesNotExist:
            user = None
        # if user exist then only below condition will run otherwise it will give error as described in else condition.
        if user is not None:
            #################### Password Generation ##########################
            import random

            letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
                       't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
                       'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
            numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
            symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

            nr_letters = 6
            nr_symbols = 1
            nr_numbers = 3
            password_list = []

            for char in range(1, nr_letters + 1):
                password_list.append(random.choice(letters))

            for char in range(1, nr_symbols + 1):
                password_list += random.choice(symbols)

            for char in range(1, nr_numbers + 1):
                password_list += random.choice(numbers)

            print(password_list)
            random.shuffle(password_list)
            print(password_list)

            password = ""  # we will get final password in this var.
            for char in password_list:
                password += char

            ##############################################################

            msg = "hello here it is your new password  " + password  # this variable will be passed as message in mail

            ############ code for sending mail ########################

            from django.core.mail import send_mail

            send_mail(
                'Your New Password',
                msg,
                'parthinfolabz19@gmail.com',
                [username],
                fail_silently=False,
            )
            # NOTE: must include below details in settings.py
            # detail tutorial - https://www.geeksforgeeks.org/setup-sending-email-in-django-project/
            # EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
            # EMAIL_HOST = 'smtp.gmail.com'
            # EMAIL_USE_TLS = True
            # EMAIL_PORT = 587
            # EMAIL_HOST_USER = 'mail from which email will be sent'
            # EMAIL_HOST_PASSWORD = 'pjobvjckluqrtpkl'   #turn on 2 step verification and then generate app password which will be 16 digit code and past it here

            #############################################

            # now update the password in model
            cuser = Login.objects.get(email=username)
            cuser.password = password
            cuser.save(update_fields=['password'])

            print('Mail sent')
            messages.info(request, 'mail is sent')
            return redirect(index)

        else:
            messages.info(request, 'This account does not exist')
        return redirect(index)

def profile(request):
    context = checksession(request)
    allarea = Area.objects.all()
    allcity = City.objects.all()
    allstate = State.objects.all()
    context.update({
        "areadetails": allarea,
        "citydetails": allcity,
        "statedetails": allstate,
    })

    if request.method == 'POST':
        uid = request.session['log_id']
        Dob = request.POST.get('dob')
        Address = request.POST.get('address')
        Images = request.FILES['images']
        Areas = request.POST.get('area')
        Cities = request.POST.get('city')
        States = request.POST.get('state')

        insertdata = UserDetail(dob=Dob, address=Address, profile=Images, area=Area(id=Areas), city=City(id=Cities), state=State(id=States), user=Login(id=uid))
        insertdata.save()
        messages.success(request,'your profile has been completed.')
        return redirect('/')
    return render(request, 'profile.html',context)

def showprofile(request):
    context = checksession(request)
    uid = request.session['log_id']
    fetchprofile = UserDetail.objects.get(user=uid)

    context.update({
        'profiledata': fetchprofile,
    })
    return render(request, 'showprofile.html', context)

def editprofile(request):
    uid = request.session['log_id']
    fetchdata = UserDetail.objects.get(user=uid)
    allarea = Area.objects.all()
    allcity = City.objects.all()
    allstate = State.objects.all()
    context = {
        'data': fetchdata,
        "areadetails": allarea,
        "citydetails": allcity,
        "statedetails": allstate,
    }
    print(context)
    return render(request, 'editprofile.html', context)

def editproductseller(request, product_id):
    context = checksession(request)
    uid = request.session['log_id']

    # Fetch the product details
    try:
        product = Product.objects.get(id=product_id, Seller=uid)
    except Product.DoesNotExist:
        # Handle the case where the product does not exist or does not belong to the seller
        # You can redirect the user to a relevant page or show an error message
        return redirect('/')  # Redirect to homepage for now

    # Pass the product details to the template context
    category = ProductCategory.objects.all()
    context['product'] = product
    context['categories'] = category

    return render(request, 'editproductseller.html', context)

def updateselller(request, product_id):
    # Assuming you are passing the product ID in the URL

    # Retrieve the product object from the database
    product = Product.objects.get(pk=product_id)

    if request.method == 'POST':
        # Update the product details based on the form submission
        product.desc = request.POST.get('desc')
        product.price = request.POST.get('price')
        product.category = request.POST.get('category')
        product.name = request.POST.get('name')
        if 'images' in request.FILES:
            file = request.FILES['images']
            product.image1 = file
        # Save the updated product object
        product.save()

        # Optionally, you can add a success message
        messages.success(request, 'Product updated successfully.')

        # Redirect to a success page or the product detail page
        return redirect('editproductseller', product_id=product.id)
    else:
        # If it's a GET request, render the form to edit the product
        return render(request, 'editproductseller.html', {'product': product})

def update(request):
    context = checksession(request)
    if request.method == 'POST':
        uid = request.session['log_id']
        dob1 = request.POST.get('dob')
        address1 = request.POST.get('address')
        Areas1 = request.POST.get('area')
        Cities1 = request.POST.get('city')
        States1 = request.POST.get('state')
        object = UserDetail.objects.get(user=uid)
        object.dob = dob1
        object.address = address1
        object.area = Area(id=Areas1)
        object.city = City(id=Cities1)
        object.state = State(id=States1)

        if 'images' in request.FILES:
            file = request.FILES['images']
            object.profile = file
        object.save()
        messages.success(request,'your profile has been completed..')

        return redirect('/showprofile')
    else:
        return render(request, 'editprofile.html', context)

def about(request):
    context = checksession(request)
    return render(request, 'about.html', context)

def contact(request):
    context = checksession(request)
    if request.method == "POST":
        Name = request.POST.get('w3lName')
        Email = request.POST.get('w3lSender')
        Phone = request.POST.get('cphone')
        Message = request.POST.get('w3lMessage')

        if Contact.objects.filter(email=Email).exists():
            messages.error(request, 'you have already filled contact details.')
            return redirect('/contact')
        else:
            contactdata = Contact(name=Name, email=Email, phone=Phone, message=Message)
            contactdata.save()
            messages.success(request, 'your contact details is saved.')
            return redirect('/')
    return render(request, 'contact.html', context)

def product_form(request):
    # Fetch sellers and product categories to populate dropdowns
    context = checksession(request)
    profile6 = context.get("profiledata")
    print(profile6)

    if profile6 == None:
        messages.error(request, "please complete your profile.")
        return redirect('profile')
    uid = request.session['log_id']
    categories = ProductCategory.objects.all()

    if request.method == 'POST':
        category_id = request.POST.get('category')
        name = request.POST.get('name')
        desc = request.POST.get('desc')
        price = request.POST.get('price')
        image = request.FILES.get('image')

        # Create or update Product instance
        category = ProductCategory.objects.get(id=category_id)

        product = Product(Seller=Login(id=uid), Cate=category, name=name, desc=desc, price=price, image1=image)
        product.save()

        # Redirect or add additional logic as needed
        messages.success(request, 'product added successfully')
        return redirect('index')

    context.update({'categories': categories})
    return render(request, 'addproductseller.html', context)

def sellerproduct(request):
    context = checksession(request)
    profile6= context.get("profiledata")
    print(profile6)

    if profile6 == None:
        messages.error(request, "please complete your profile.")
        return redirect('profile')
    uid = request.session['log_id']  # Assuming you have user authentication
    products = Product.objects.filter(Seller=uid)

    context.update({"productdetails": products})
    return render(request, 'sellershowproduct.html', context)

def ecommerce(request):
    # Assuming checksession returns a dictionary
    context = checksession(request)

    if context is None:
        context = {}  # Initialize context as an empty dictionary if checksession returns None

    product = Product.objects.all()
    category = ProductCategory.objects.all()
    context["productdetails"] = product  # Update the context dictionary directly
    context["product_categories"] = category
    return render(request, 'ecommerce.html', context)

def ecommercescat(request,catid):
    context = checksession(request)
    product = Product.objects.filter(Cate=ProductCategory(id=catid))
    context.update({
        'productdetails':product
    })
    return render (request,'ecommercecat.html',context)

def ecommerce_cart(request):
    context = checksession(request)
    uid = request.session['log_id']  # Assuming you have user authentication
    cart_items = productCart.objects.filter(user__id=uid, Order_status=0)  # Adjust the filter criteria as needed

    for item in cart_items:
        item.total_price = item.product.price * item.Quantity

    total_price2 = sum(item.product.price * item.Quantity for item in cart_items)

    context.update({'cartdetails': cart_items, 'total_price2': total_price2})

    return render(request, 'ecommerce-cart.html', context)

def productdetails(request, product_id):
    context = checksession(request)
    product = Product.objects.get(id=product_id)
    context.update({'product': product})
    return render(request,'ecommerce-single.html', context)

def add_to_cart(request):
    uid = request.session['log_id']
    if request.method == 'POST':
        pid = request.POST.get('pid')
        pprice = request.POST.get('price')
        quantity = request.POST.get('quantity')
        print(quantity)
        total = int(pprice) * int(quantity)
        print(pid)
        print(pprice)
        print(quantity)
        print(total)

        existing_item = productCart.objects.filter(user=Login(id=uid), product=pid, Order_status=0).first()

        if existing_item:
            existing_item.Quantity += int(quantity)
            existing_item.save()
            messages.success(request, 'Your Product added in cart successfully')
        else:
            productdata = productCart(user=Login(id=uid), product=Product(id=pid), Price=total, Quantity=quantity, Order_id=0, Order_status=0, timeStamp="")
            productdata.save()
            messages.success(request, 'Your Product added in cart successfully')

        return redirect('/ecommerce-cart')
    else:
        return redirect('ecommerce', id=pid)

def sellershoworder(request):
    context = checksession(request)
    profile6 = context.get("profiledata")
    print(profile6)

    if profile6 == None:
        messages.error(request, "please complete your profile.")
        return redirect('profile')
    uid = request.session['log_id']
    sellers_products = Product.objects.filter(Seller=Login(id=uid))
    getdetails =  productCart.objects.filter(product__in = sellers_products , Order_status=1)
    context.update({
        "sellerorderdetails":getdetails
    })
    return render(request, 'sellershoworder.html', context)

def sellervieworder(request,id):
    context = checksession(request)
    order = product_order.objects.get(id=id)
    orderid = order.id
    products = productCart.objects.filter(Order_id=orderid, Order_status=1)

    context.update({'orderitems': products})
    return render(request, 'sellervieworder.html', context)

def payment(request):
    context = checksession(request)
    uid = request.session['log_id']
    orderdata = product_order.objects.filter(user=uid)
    context.update({'orderdetails': orderdata})
    return render(request, 'payment.html', context)

def vieworder(request,id):
    context = checksession(request)
    user_id = request.session['log_id']
    order = product_order.objects.get(id=id, user=user_id)
    orderid = order.id
    products = productCart.objects.filter(user=user_id, Order_id=orderid, Order_status=1)

    context.update({'orderitems': products})
    return render(request, 'vieworder.html', context)

def placeorder(request):
    uid = request.session['log_id']

    # fetch the user's cart items
    cart_items = productCart.objects.filter(user=Login(id=uid), Order_status=0)
    print(cart_items)

    #calculate total amount
    total_amount = sum(item.Price for item in cart_items)
    print(total_amount)

    if request.method == 'POST':
        address = request.POST.get('address')
        print(address)
        payment_method = request.POST.get('payment_method')  # assuming a field for payment method
        print(payment_method)

        # if request.GET.get('payment_method'):
        #     payment_method = request.GET['payment_method']
        if payment_method == "offline":
            order = product_order(totalAmount=total_amount, user=Login(id=uid), Address=address, order_status='Placed', Payment_status='Pending', Date_time="")  # assuming initial payment status is pending
            order.save()

            order_id = order.id

            # update cart item with order details

            for item in cart_items:
                item.Order_id = order_id
                item.Order_status = 1  # Update order status in the cart item
                item.save()

            insertpayment = ecommercePayment(user=Login(id=uid), order_id=product_order(id=order_id), amount=total_amount, transaction_id="None", timestamp="", payment_method=payment_method, payment_status="complete")
            insertpayment.save()

            messages.success(request, 'order placed successfully')
            # return redirect(order details, order_id=order.id)
            return redirect('/payment')

        elif payment_method == "online":
            cardNumber = request.POST.get('cardNumber')
            cvv = request.POST.get('cvv')
            expiryDate = request.POST.get('expiryDate')

            carddata = CardDetail.objects.first()
            number = carddata.card_number
            balance = carddata.card_balance
            expdate = carddata.exp_date
            ccvv = carddata.card_cvv

            if cardNumber == number and int(total_amount) < balance and expiryDate == expdate and cvv == ccvv:

                order = product_order(
                    totalAmount=total_amount,
                    user=Login(id=uid),
                    Address=address,
                    order_status='Placed',
                    Payment_status='complete',
                    Date_time=""
                )
                order.save()
                order_id = order.id
                # Update cart items with the order details
                for item in cart_items:
                    item.Order_id = order.id
                    item.Order_status = 1  # Update order status in the cart item
                    item.save()

                import uuid
                trans = str(uuid.uuid4())
                print(trans)
                insertpayment = ecommercePayment(user=Login(id=uid), order_id=product_order(id=order_id),
                                                 amount=total_amount, transaction_id=trans, timestamp="",
                                                 payment_method="online", payment_status="complete")
                insertpayment.save()


                messages.success(request, "Payment is Done Your order placed successfully..")
                return redirect('/payment')
            else:
                messages.error(request,"your transaction is failed..")
                return redirect('/ecommerce-cart')
        else:
            messages.error(request, 'some error occurs..')
            return redirect('/')
    return render(request, "index.html")

def removefromcart(request, id):
    uid = request.session['log_id']
    products = productCart.objects.get(id=id, user=uid, Order_status=0)
    products.delete()
    return redirect('/ecommerce-cart')

def gallery(request):
    return render(request, 'gallery.html')

def service(request):
    context = checksession(request)
    return render(request, 'services.html', context)

def productfeedback(request, order_id):
    context = checksession(request)
    context.update({"order_id" : order_id})
    return render(request, 'feedback.html', context)

def storefeedback(request):
    context = checksession(request)
    user_id = request.session.get('log_id')
    if request.method == 'POST':
        ratings = request.POST.get('ratings')
        feedback_message = request.POST.get('feedback_message')
        order_id = request.POST.get('order_id')

        if Feedback.objects.filter(order_id=order_id).exists():
            messages.error(request, 'you have already filled feedback.')
            return redirect('/payment')
        else:
        # Assuming 'product' is a ForeignKey in the Feedback model pointing to Product
            feedback = Feedback.objects.create(
                user=Login(id=user_id),
                order_id=product_order(id=order_id),
                ratings=ratings,
                comment=feedback_message,
            )
        messages.success(request, "feedback is submitted")
        return redirect(payment)
    return render(request, 'index.html', context)

def complaint_submit(request):
    context = checksession(request)
    uid = request.session['log_id']
    allorder = product_order.objects.filter(user=uid)
    context.update({"orderdetails": allorder})

    if request.method == "POST":
        order1 = request.POST.get('orders')
        sub = request.POST.get('subject1')
        desc = request.POST.get('description1')

        complaindata = Complaint(user=Login(id=uid), order_id=product_order(id=order1), subject=sub, description=desc)
        complaindata.save()
        messages.success(request ,'your complain has been sent successfully')
        return redirect('/')

    return render(request, 'Complaint.html', context)

def deleteProduct(request, eid):
    object = Product.objects.get(id=eid)
    object.delete()
    messages.success(request, "Product Deleted !")
    return redirect(index)

def updateorder(request,did):
    try:
        orders = productCart.objects.get(id=did)
        print(orders)
        orders.status_product = "Accepted"
        orders.save()
        messages.success(request, 'Data Updated Successfully.')
        return redirect('/sellershoworder')
    except:
        messages.error(request, 'Error occurred')
    return redirect('/')

def rejectorder(request,did):
    try:
        orders = productCart.objects.get(id=did)
        print(orders)
        orders.status_product = "Rejected"
        orders.save()
        messages.success(request, 'Data Updated Successfully.')
        return redirect('/sellershoworder')
    except:
        messages.error(request, 'Error occurred')
    return redirect('/')

def payment_receipt(request):
    context = checksession(request)
    uid = request.session['log_id']
    receipt = ecommercePayment.objects.filter(user=uid)
    print(receipt)
    context.update({'payment_items': receipt})
    return render(request, 'paymentreceipt.html', context)

from django.db.models import Q

def findproduct(request):
    context = checksession(request)
    if context == None:
        itemname = request.POST.get("itemname")
        finddata = Product.objects.filter(Q(name__contains=itemname) | Q(Cate__cateName__icontains=itemname))
        return render(request,"ecommercecat.html", {"productdetails":finddata})
    else:
        context = checksession(request)
        itemname = request.POST.get("itemname")
        finddata = Product.objects.filter(Q(name__contains=itemname) | Q(Cate__cateName__icontains=itemname))
        context.update({"productdetails":finddata})
        return render(request,"ecommercecat.html", context)


def findproductseller(request):
    uid = request.session['log_id']
    context = checksession(request)
    itemname = request.POST.get("itemname")
    finddata2 = Product.objects.filter(Q(Seller=uid) & (Q(name__contains=itemname) | Q(Cate__cateName__icontains=itemname)))
    context.update({
        "productdetails":finddata2
    })
    return render(request,"sellershowproduct.html",context)



