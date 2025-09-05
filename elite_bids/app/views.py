from django.shortcuts import render
from app.models import AdminMaster
from app.models import Vendor
from app.models import Company
from app.models import Category
from app.models import SubCategory
from app.models import Product
from app.models import Blog
from app.models import Register
from app.models import Cart
from app.models import Contact
from app.models import Order
from app.models import Request
from app.models import Payment
from app.models import PurchasedProducts

from django.http import HttpResponse
from django.contrib.auth.models import Permission
from django.http import JsonResponse
from django.core.mail import EmailMessage
import pymongo
from rest_framework import serializers
import json
import datetime

# from pymongo import MongoClient

# login


def openLogin(request):
    return render(request, "index.html", {})


def login(request):

    role = request.POST["selRole"]

    if role == "Admin":
        if AdminMaster.objects.filter(
            ad_email=request.POST["txtEmail"],
            ad_password=request.POST["txtPassword"],
            ad_status="0",
        ).exists():
            admin_json = AdminMaster.objects.filter(
                ad_email=request.POST["txtEmail"]
            ).values()
            data = list(admin_json)
            dictValue = data[0]
            request.session["email"] = dictValue["ad_email"]
            request.session["role"] = dictValue["ad_role"]
            request.session["name"] = dictValue["ad_name"]
            return HttpResponse(dictValue["ad_role"])
        else:
            return HttpResponse("0")

    elif role == "Vendor":
        if Vendor.objects.filter(
            vd_email=request.POST["txtEmail"],
            vd_password=request.POST["txtPassword"],
            vd_status="0",
        ).exists():
            vendor_json = Vendor.objects.filter(
                vd_email=request.POST["txtEmail"]
            ).values()
            data2 = list(vendor_json)
            dictValue1 = data2[0]
            request.session["email"] = dictValue1["vd_email"]
            request.session["role"] = dictValue1["vd_role"]
            request.session["name"] = dictValue1["vd_name"]
            return HttpResponse(dictValue1["vd_role"])
        else:
            return HttpResponse("0")

    else:
        if Company.objects.filter(
            wh_email=request.POST["txtEmail"],
            wh_password=request.POST["txtPassword"],
            wh_status="0",
        ).exists():
            Company_json = Company.objects.filter(
                wh_email=request.POST["txtEmail"]
            ).values()
            data3 = list(Company_json)
            dictValue2 = data3[0]
            request.session["email"] = dictValue2["wh_email"]
            request.session["role"] = dictValue2["wh_role"]
            request.session["name"] = dictValue2["wh_name"]
            return HttpResponse(dictValue2["wh_role"])
        else:
            return HttpResponse("0")


def logout(request):
    request.session.delete()
    return render(request, "index.html", {})


# admin details
def adminMaster(request):
    return render(request, "admin/admin_master.html", {})


def getData(request):
    products_json = AdminMaster.objects.filter(ad_status="0").values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def add(request):
    lclID = AdminMaster.objects.count()
    status = "0"
    request.session["username"] = request.POST["txtEmail"]

    lclNewID = lclID + 1

    AdminMaster.objects.create(
        ad_id=lclNewID,
        ad_name=request.POST["txtName"],
        ad_mobile=request.POST["txtMobileNo"],
        ad_email=request.POST["txtEmail"],
        ad_password=request.POST["txtPassword"],
        ad_role=request.POST["selRole"],
        ad_status=status,
    )

    return HttpResponse()
    # post.save()
    # pass


def update(request):
    AdminMaster.objects.filter(ad_id=request.POST["id"]).update(
        ad_name=request.POST["txtName1"],
        ad_mobile=request.POST["txtMobileNo1"],
        ad_email=request.POST["txtEmail1"],
        ad_role=request.POST["selRole1"],
    )
    return HttpResponse()
    # pass


def delete(request):
    AdminMaster.objects.filter(ad_id=request.POST["id"]).update(ad_status="1")
    return HttpResponse()


# vendor details


def vendor(request):
    if "email" in request.session:
        return render(request, "admin/vendor.html", {})
    else:
        return render(request, "index.html", {})


def getVendorData(request):

    vendor_json = Vendor.objects.filter(vd_status="0").values()
    data = list(vendor_json)
    value = JsonResponse(data, safe=False)
    return value


def addVendor(request):
    # count collection
    lclID = Vendor.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Vendor.objects.create(
        vd_id=lclNewID,
        vd_shop_name=request.POST["txtShopName"],
        vd_name=request.POST["txtName"],
        vd_mobile=request.POST["txtMobileNo"],
        vd_email=request.POST["txtEmail"],
        vd_password=request.POST["txtPassword"],
        vd_role=request.POST["selRole"],
        vd_status=status,
        vd_created_by=request.session["email"],
    )

    return HttpResponse()
    # post.save()
    # pass


def updateVendor(request):
    Vendor.objects.filter(vd_id=request.POST["id"]).update(
        vd_shop_name=request.POST["txtShopName1"],
        vd_name=request.POST["txtName1"],
        vd_mobile=request.POST["txtMobileNo1"],
        vd_email=request.POST["txtEmail1"],
    )
    return HttpResponse()
    # pass


def deleteVendor(request):

    Vendor.objects.filter(vd_id=request.POST["id"]).update(vd_status="1")
    return HttpResponse()


# Company details


def company(request):
    if "email" in request.session:
        return render(request, "admin/Company.html", {})
    else:
        return render(request, "index.html", {})


def webMyRequests(request):
    if "web_email" in request.session:
        return render(request, "web/my_requests.html", {})
    else:
        return render(request, "web/web_login.html", {})


def getCompanyData(request):

    Company_json = Company.objects.filter(wh_status="0").values()
    data = list(Company_json)
    value = JsonResponse(data, safe=False)
    return value


def addCompany(request):
    lclID = Company.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Company.objects.create(
        wh_id=lclNewID,
        wh_shop_name=request.POST["txtShopName"],
        wh_name=request.POST["txtName"],
        wh_mobile=request.POST["txtMobileNo"],
        wh_email=request.POST["txtEmail"],
        wh_password=request.POST["txtPassword"],
        wh_role=request.POST["selRole"],
        wh_status=status,
        wh_created_by=request.session["email"],
    )

    return HttpResponse()


def updateCompany(request):
    Company.objects.filter(wh_id=request.POST["id"]).update(
        wh_shop_name=request.POST["txtShopName1"],
        wh_name=request.POST["txtName1"],
        wh_mobile=request.POST["txtMobileNo1"],
        wh_email=request.POST["txtEmail1"],
    )
    return HttpResponse()


def deleteCompany(request):
    Company.objects.filter(wh_id=request.POST["id"]).update(wh_status="1")
    return HttpResponse()


# payment


def payment(request):
    return render(request, "vendor/payment.html", {})


def companyPayment(request):
    return render(request, "company/company_payment.html", {})


def updatePayment(request):
    json = Payment.objects.filter(pm_status="0", pm_id=request.POST["id"]).values()
    data = list(json)
    dictValue = data[0]

    lclTotalAmt = int(dictValue["pm_total_amt"])
    lclBalanceAmt = int(dictValue["pm_balance_amt"])
    lclPaidAmt = int(dictValue["pm_paid_amt"])

    lclTotalBalanceAmt = lclBalanceAmt - (int(request.POST["txtAmount"]))
    lclTotalPaidAmt = int(request.POST["txtAmount"]) + lclPaidAmt

    lclMailTotalBalanceAmt = str(lclTotalBalanceAmt)
    lclMailTotalPaidAmt = str(lclTotalPaidAmt)

    Payment.objects.filter(pm_id=request.POST["id"]).update(
        pm_balance_amt=lclTotalBalanceAmt, pm_paid_amt=lclTotalPaidAmt
    )
    # email = EmailMessage('Payment Details', 'Total Amount ' + dictValue['pm_total_amt'] + ' Total Balance Amount ' + lclMailTotalBalanceAmt + ' Total Paid Amount ' + lclMailTotalPaidAmt, to=[dictValue['pm_created_by']])
    # email.send()
    return HttpResponse()


def getPayment(request):
    json = Payment.objects.filter(
        pm_status="0", pm_created_by=request.session["email"]
    ).values()
    data = list(json)
    value = JsonResponse(data, safe=False)
    return value


def getCompanyPayment(request):
    json = Payment.objects.filter(
        pm_status="0", pm_company_mail=request.session["email"]
    ).values()
    data = list(json)
    value = JsonResponse(data, safe=False)
    return value


# categories details


def categories(request):
    if "email" in request.session:
        if request.session["role"] == "Vendor":
            return render(request, "vendor/categories.html", {})
        else:
            return render(request, "Company/categories.html", {})
    else:
        return render(request, "index.html", {})


def getCategoryData(request):

    if request.session["role"] == "Vendor":
        category_json = Category.objects.filter(
            ca_status="0", ca_created_by=request.session["email"]
        ).values()
        data = list(category_json)
        value = JsonResponse(data, safe=False)
        return value
    else:
        category_json = Category.objects.filter(
            ca_status="0", ca_created_by=request.session["email"]
        ).values()
        data = list(category_json)
        value = JsonResponse(data, safe=False)
        return value


def addCategory(request):
    # count collection
    lclID = Category.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Category.objects.create(
        ca_id=lclNewID,
        ca_name=request.POST["txtName"],
        ca_status=status,
        ca_created_by=request.session["email"],
    )

    return HttpResponse()


def updateCategory(request):
    Category.objects.filter(ca_id=request.POST["id"]).update(
        ca_name=request.POST["txtName1"]
    )
    return HttpResponse()


def deleteCategory(request):
    Category.objects.filter(ca_id=request.POST["id"]).update(ca_status="1")
    return HttpResponse()


# Sub categories details


def subCategories(request):
    if "email" in request.session:
        if request.session["role"] == "Vendor":
            return render(request, "vendor/sub_categories.html", {})
        else:
            return render(request, "Company/sub_categories.html", {})
    else:
        return render(request, "index.html", {})


def getSubCategoryData(request):

    if request.session["role"] == "Vendor":
        subCategory_json = SubCategory.objects.filter(
            sc_status="0", sc_created_by=request.session["email"]
        ).values()
        data = list(subCategory_json)
        value = JsonResponse(data, safe=False)
        return value
    else:
        subCategory_json = SubCategory.objects.filter(
            sc_status="0", sc_created_by=request.session["email"]
        ).values()
        data = list(subCategory_json)
        value = JsonResponse(data, safe=False)
        return value


def addSubCategory(request):
    # count collection
    lclID = SubCategory.objects.count()
    status = "0"
    lclNewID = lclID + 1

    SubCategory.objects.create(
        sc_id=lclNewID,
        sc_category=request.POST["selCategory"],
        sc_name=request.POST["txtName"],
        sc_status=status,
        sc_created_by=request.session["email"],
    )

    return HttpResponse()


def updateSubCategory(request):
    SubCategory.objects.filter(sc_id=request.POST["id"]).update(
        sc_category=request.POST["selCategory1"], sc_name=request.POST["txtName1"]
    )
    return HttpResponse()
    # pass


def deleteSubCategory(request):

    SubCategory.objects.filter(sc_id=request.POST["id"]).update(sc_status="1")
    return HttpResponse()


# product details


def companyProduct(request):
    return render(request, "vendor/company_product.html", {})


def getCompanyProductData(request):
    products_json = Product.objects.filter(ap_status="0").values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def product(request):

    if "email" in request.session:
        if request.session["role"] == "Vendor":
            return render(request, "vendor/product.html", {})
        else:
            return render(request, "Company/product.html", {})
    else:
        return render(request, "index.html", {})


def getProductData(request):
    if request.session["role"] == "Admin":
        products_json = Product.objects.filter(ap_status="0").values()
        data = list(products_json)
        value = JsonResponse(data, safe=False)
        return value
    else:
        # print(request.session['email'])
        products_json = Product.objects.filter(
            ap_status="0", ap_created_by=request.session["email"]
        ).values()
        data = list(products_json)
        value = JsonResponse(data, safe=False)
        return value


def addProduct(request):
    # post = AdminMaster(first_name=request.POST.get("Karthik"), last_name=request.POST.get("Hanasi"))
    # count collection
    lclID = Product.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Product.objects.create(
        ap_id=lclNewID,
        ap_category=request.POST["selCategory"],
        ap_sub_category=request.POST["selSubCategory"],
        ap_image=request.FILES["filePhoto"],
        ap_name=request.POST["txtName"],
        ap_retail_rate=request.POST["txtRetailRate"],
        ap_wholesale_rate=request.POST["txtWholesaleRate"],
        ap_description=request.POST["txtDesc"],
        ap_total_quantity=request.POST["txtTotalQuantity"],
        ap_status=status,
        ap_role=request.session["role"],
        ap_created_by=request.session["email"],
        ap_created_name=request.session["name"],
    )

    return HttpResponse()


def updateProduct(request):
    Product.objects.filter(ap_id=request.POST["id"]).update(
        ap_category=request.POST["selCategory1"],
        ap_sub_category=request.POST["selSubCategory1"],
        ap_name=request.POST["txtName1"],
        ap_retail_rate=request.POST["txtRetailRate1"],
        ap_wholesale_rate=request.POST["txtWholesaleRate1"],
        ap_description=request.POST["txtDesc1"],
        ap_total_quantity=request.POST["txtTotalQuantity1"],
    )
    return HttpResponse()
    # pass


def deleteProduct(request):
    Product.objects.filter(ap_id=request.POST["id"]).update(ap_status="1")
    return HttpResponse()


def getSubCategory(request):

    subCategory_json = SubCategory.objects.filter(
        sc_status="0", sc_category=request.POST["selCategory"]
    ).values()
    data = list(subCategory_json)
    value = JsonResponse(data, safe=False)
    return value


# blog
def blog(request):
    if request.session["email"]:
        return render(request, "admin/blog.html", {})


def addBlog(request):
    # count collection
    lclID = Blog.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Blog.objects.create(
        bl_id=lclNewID,
        bl_image=request.FILES["phPhoto"],
        bl_title=request.POST["txtTitle"],
        bl_content=request.POST["txtContent"],
        bl_date=request.POST["txtDate"],
        bl_status=status,
        bl_created_by=request.session["email"],
    )
    return HttpResponse()


def getBlogData(request):

    blog_json = Blog.objects.filter(bl_status="0").values()
    data = list(blog_json)
    value = JsonResponse(data, safe=False)
    return value


def updateBlog(request):
    Blog.objects.filter(bl_id=request.POST["id"]).update(
        bl_title=request.POST["txtTitle1"],
        bl_content=request.POST["txtContent1"],
        bl_date=request.POST["txtDate1"],
    )
    return HttpResponse()


def deleteBlog(request):

    Blog.objects.filter(bl_id=request.POST["id"]).update(bl_status="1")
    return HttpResponse()


# news end


# order details


def order(request):
    return render(request, "vendor/order.html", {})


def getOrderData(request):
    order_json = PurchasedProducts.objects.filter(
        ps_vendor_email=request.session["email"]
    ).values()
    data = list(order_json)
    value = JsonResponse(data, safe=False)
    return value


# Vendor Request products


def request(request):
    return render(request, "vendor/request.html", {})


def addRequestProduct(request):
    lclID = Request.objects.count()
    status = "0"
    lclNewID = lclID + 1

    product_json = Product.objects.filter(ap_name=request.POST["selProduct"]).values()
    data = list(product_json)
    dictValue = data[0]

    Request.objects.create(
        rq_id=lclNewID,
        rq_company=request.POST["selCompany"],
        rq_vendor=request.session["name"],
        rq_product=request.POST["selProduct"],
        rq_retail_price=dictValue["ap_retail_rate"],
        rq_wholesale_price=dictValue["ap_wholesale_rate"],
        rq_total_quantity=request.POST["txtTotalQuantity"],
        rq_request="Requested",
        rq_status=status,
        rq_created_by=request.session["email"],
    )
    return HttpResponse()


def getRequestData(request):

    dataJson = Request.objects.filter(rq_created_by=request.session["email"]).values()
    data = list(dataJson)
    value = JsonResponse(data, safe=False)
    return value


def updateRequest(request):
    request_id = request.POST["id"]
    jsonData = Request.objects.filter(rq_id=request_id).values()
    data = list(jsonData)
    if data:
        dictValue = data[0]
        Request.objects.filter(rq_id=request_id).update(rq_status="SOLD")
        Request.objects.filter(rq_product_name=dictValue["rq_product_name"]).exclude(
            rq_id=request_id
        ).delete()
    else:
        print("Request ID not found")

    return HttpResponse()


# Company requested products
def requests(request):
    return render(request, "Company/requests.html", {})


def updateRequests(request):

    product_json = Product.objects.filter(ap_name=request.POST["txtName"]).values()
    data = list(product_json)
    dictValue = data[0]
    Qty = dictValue["ap_total_quantity"]
    Qty1 = request.POST["txtQty"]
    lclTotalQTY = int(Qty) + int(Qty1)

    Product.objects.filter(ap_name=request.POST["txtName"]).update(
        ap_total_quantity=lclTotalQTY
    )
    Request.objects.filter(rq_id=request.POST["id"]).update(rq_request="Approved")

    # check company exist or not
    # lclTotalAmt = int(Qty1) * int(request.POST['txtPrice'])
    if Payment.objects.filter(
        pm_company=request.session["name"], pm_created_by=request.POST["txtEmail"]
    ).exists():
        payment_json = Payment.objects.filter(
            pm_company=request.session["name"], pm_created_by=request.POST["txtEmail"]
        ).values()
        data = list(payment_json)
        dictValue = data[0]
        # print(dictValue['pm_total_amt'])
        lclGrandTotal = int(dictValue["pm_total_amt"]) + int(
            request.POST["txtTotalPrice"]
        )

        Payment.objects.filter(
            pm_company=request.session["name"], pm_created_by=request.POST["txtEmail"]
        ).update(pm_total_amt=lclGrandTotal)

    else:
        # payment table
        lclID = Payment.objects.count()
        status = "0"
        lclNewID = lclID + 1

        now = datetime.datetime.now()
        dateNow = now.strftime("%Y-%m-%d")

        Payment.objects.create(
            pm_id=lclNewID,
            pm_company=request.session["name"],
            pm_vendor=request.POST["txtVendorName"],
            pm_total_amt=request.POST["txtTotalPrice"],
            pm_balance_amt=request.POST["txtTotalPrice"],
            pm_paid_amt="0",
            pm_date=dateNow,
            pm_status=status,
            pm_created_by=request.POST["txtEmail"],
            pm_company_mail=request.session["email"],
        )

    return HttpResponse()


# contact details


def contactDetails(request):
    return render(request, "admin/contact_details.html", {})


def getcontactDetailsData(request):

    contact_json = Contact.objects.filter(cn_status="0").values()
    data = list(contact_json)
    value = JsonResponse(data, safe=False)
    return value


def deleteContact(request):

    Contact.objects.filter(cn_id=request.POST["id"]).update(cn_status="1")
    return HttpResponse()


# web views starts
def webIndex(request):
    return render(request, "web/web_index.html", {})


def about(request):
    return render(request, "web/web_about.html", {})


def contact(request):
    return render(request, "web/contact.html", {})


def checkout(request):
    # print(request.GET.get('qty'));
    request.session["product_id"] = request.GET.get("id")
    return render(request, "web/checkout.html", {})


def shop(request):
    return render(request, "web/shop.html", {})


def webBlog(request):
    return render(request, "web/blog.html", {})


def blogDetail(request):
    return render(request, "web/blog_details.html", {})


def userOrderDetails(request):
    return render(request, "web/user_order_details.html", {})


def vendor_profit(request):
    return render(request, "vendor/vendor_profit.html", {})


def checkProfitVendor(request):
    products_json = PurchasedProducts.objects.filter(
        ps_date__gte=request.POST["txtFromDate"],
        ps_date__lte=request.POST["txtToDate"],
        ps_vendor_email=request.session["email"],
    ).values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def company_profit(request):
    return render(request, "company/company_profit.html", {})


def checkProfitCompany(request):
    products_json = Payment.objects.filter(
        pm_date__gte=request.POST["txtFromDate"],
        pm_date__lte=request.POST["txtToDate"],
        pm_company_mail=request.session["email"],
    ).values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def productDetail(request):
    # print()
    request.session["product_id"] = request.GET.get("id")
    return render(request, "web/product_detail.html", {})


# def payment(request):
# return render(request, 'web/payment.html', {})


def paymentSuccess(request):
    Order.objects.filter(
        or_ordered_by=request.session["web_email"], or_status="0"
    ).update(or_transaction_id=request.GET.get("transaction_id"), or_status="1")
    Cart.objects.filter(ct_ordered_by=request.session["web_email"]).update(
        ct_status="1"
    )
    return render(request, "web/pay_success.html", {})


def cart(request):
    return render(request, "web/cart.html", {})


def addCart(request):

    if "web_email" in request.session:
        products_json = Product.objects.filter(
            ap_id=request.session["product_id"]
        ).values()
        data = list(products_json)
        dictValue = data[0]

        lclID = Cart.objects.count()
        status = "0"
        lclNewID = lclID + 1

        Cart.objects.create(
            ct_id=lclNewID,
            ct_name=dictValue["ap_name"],
            ct_image=dictValue["ap_image"],
            ct_weight=request.POST["selQTY"],
            ct_price=dictValue["ap_retail_rate"],
            ct_total_amount=request.POST["txtTotalAmt"],
            ct_ordered_by=request.session["web_email"],
            ct_status=status,
            ct_created_by=dictValue["ap_created_by"],
        )
        return HttpResponse("1")
    else:
        return HttpResponse("0")


def addRequest(request):

    if "web_email" in request.session:

        products_json = Product.objects.filter(
            ap_id=request.session["product_id"]
        ).values()
        data = list(products_json)
        dictValue = data[0]

        if (
            Request.objects.filter(
                rq_ordered_by=request.session["web_email"],
                rq_product_name=dictValue["ap_name"],
            ).count()
            == 0
        ):

            Request.objects.create(
                rq_image=dictValue["ap_image"],
                rq_material_price=dictValue["ap_retail_rate"],
                rq_new_price=request.POST["txtBidProductPrice"],
                rq_user_name=request.session["web_name"],
                rq_product_name=dictValue["ap_name"],
                rq_qty=request.POST["selQTY"],
                rq_ordered_by=request.session["web_email"],
                rq_created_by=dictValue["ap_created_by"],
            )
            return HttpResponse("1")

        else:
            return HttpResponse("10")
    else:
        return HttpResponse("0")


def updatePaymentStatus(request):

    if "web_email" in request.session:
        Request.objects.filter(rq_id=request.POST["id"]).update(
            rq_payment_status="SUCCESS", rq_razor_pay_id=request.POST["razorPayid"]
        )
        return HttpResponse("1")

    else:
        return HttpResponse("10")


def getCart(request):
    cart_json = Cart.objects.filter(
        ct_status="0", ct_ordered_by=request.session["web_email"]
    ).values()
    data = list(cart_json)
    value = JsonResponse(data, safe=False)
    return value


def getMyRequests(request):
    dataJson = Request.objects.filter(
        rq_ordered_by=request.session["web_email"]
    ).values()
    data = list(dataJson)
    value = JsonResponse(data, safe=False)
    return value


def register(request):
    return render(request, "web/register.html", {})


def newRegister(request):

    if Register.objects.filter(
        rg_email=request.POST["txtEmail"], rg_mobile=request.POST["txtMobileNo"]
    ).exists():
        return HttpResponse("10")
    else:
        lclID = Register.objects.count()
        status = "0"
        lclNewID = lclID + 1

        Register.objects.create(
            rg_id=lclNewID,
            rg_name=request.POST["txtName"],
            rg_mobile=request.POST["txtMobileNo"],
            rg_email=request.POST["txtEmail"],
            rg_password=request.POST["txtPassword"],
            rg_address=request.POST["txtAddress"],
        )

        return HttpResponse("0")


def loginWeb(request):
    return render(request, "web/web_login.html", {})


def webLogin(request):
    if Register.objects.filter(
        rg_email=request.POST["txtEmailLogin"],
        rg_password=request.POST["txtPasswordLogin"],
    ).exists():

        jsonData = Register.objects.filter(
            rg_email=request.POST["txtEmailLogin"]
        ).values()
        data = list(jsonData)
        dictValue = data[0]
        request.session["web_name"] = dictValue["rg_name"]
        request.session["web_email"] = dictValue["rg_email"]

        return HttpResponse("1")
    else:
        return HttpResponse("0")


def checkoutPayment(request):
    lclID = Order.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Order.objects.create(
        or_id=lclNewID,
        or_name=request.POST["txtName"],
        or_weight=0,
        or_rate=0,
        or_total_amount=request.POST["totalAmt"],
        or_address=request.POST["txtAddress"],
        or_date=request.POST["txtDate"],
        or_ordered_by=request.session["web_email"],
        or_status=status,
        # or_created_by = request.POST['email'],
    )

    productImage = request.POST["productImage"].split("<>")
    productQTY = request.POST["productQTY"].split("<>")
    productName = request.POST["productName"].split("<>")
    productPrice = request.POST["productPrice"].split("<>")
    productTotal = request.POST["productTotal"].split("<>")
    productVendor = request.POST["productVendor"].split("<>")
    k = 0

    for i in productQTY:

        lclID1 = PurchasedProducts.objects.count()
        status = "0"
        lclNewID1 = lclID1 + 1

        now = datetime.datetime.now()
        dateNow = now.strftime("%Y-%m-%d")

        PurchasedProducts.objects.create(
            ps_id=lclNewID1,
            ps_or_id=lclNewID,
            ps_product_name=productName[k],
            ps_image=productImage[k],
            ps_weight=productQTY[k],
            ps_price=productPrice[k],
            ps_total_amt=productTotal[k],
            ps_date=dateNow,
            ps_status=status,
            ps_vendor_email=productVendor[k],
            ps_user_name=request.POST["txtName"],
            ps_user_email=request.session["web_email"],
        )

        product_json = Product.objects.filter(ap_name=productName[k]).values()
        data = list(product_json)
        dictValue = data[0]
        # print(dictValue);
        Qty = dictValue["ap_total_quantity"]

        lclTotalQTY = int(Qty) - int(productQTY[k])

        Product.objects.filter(ap_name=productName[k]).update(
            ap_total_quantity=lclTotalQTY
        )
        k += 1

    return HttpResponse()


def getUserOrderDetails(request):
    product_json = PurchasedProducts.objects.filter(
        ps_status="0", ps_user_email=request.session["web_email"]
    ).values()
    data = list(product_json)
    value = JsonResponse(data, safe=False)
    return value


def checkCheckout(request):
    if "web_email" in request.session:
        return HttpResponse(request.session["product_id"])
    else:
        return HttpResponse(0)


def getBuyNowURL(request):
    if "product_id" in request.session:
        products_json = Product.objects.filter(
            ap_id=request.session["product_id"]
        ).values()
        data = list(products_json)
        value = JsonResponse(data, safe=False)
        return value
    else:
        return HttpResponse(0)


def getHomeCategories(request):
    category_json = Category.objects.filter(ca_status="0")[:4].values()
    data = list(category_json)
    value = JsonResponse(data, safe=False)
    return value


def getHomeProducts(request):
    products_json = Product.objects.filter(ap_status="0")[:8].values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def getSingleItem(request):
    products_json = Product.objects.filter(ap_id=request.session["product_id"]).values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def getReview(request):
    products_json = Review.objects.filter(ap_id=request.POST["txtProductID"]).values()
    data = list(products_json)
    value = JsonResponse(data, safe=False)
    return value


def submitReview(request):

    lclID = Order.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Review.objects.create(
        rv_id=lclNewID,
        rv_ap_id=request.session["product_id"],
        rv_name=request.POST["txtName"],
        rv_email=request.POST["txtEmail"],
        rv_message=request.POST["txtMessage"],
        rv_status=status,
    )

    return HttpResponse()


def cancelItem(request):
    Request.objects.filter(rq_id=request.POST["id"]).delete()
    return HttpResponse()


def getBlogDetailData(request):

    blog_json = Blog.objects.filter(
        bl_status="0", bl_id=request.POST["txtBlogID"]
    ).values()
    data = list(blog_json)
    value = JsonResponse(data, safe=False)
    return value


def webContact(request):

    lclID = Contact.objects.count()
    status = "0"
    lclNewID = lclID + 1

    Contact.objects.create(
        cn_id=lclNewID,
        cn_name=request.POST["txtName"],
        cn_email=request.POST["txtEmail"],
        cn_subject=request.POST["txtSubject"],
        cn_message=request.POST["txtMessage"],
        cn_status=status,
        # cn_created_by = request.session['email']
    )
    return HttpResponse()


def stock(request):
    if "email" in request.session:
        if request.session["role"] == "Vendor":
            return render(request, "vendor/stock.html", {})
        else:
            return render(request, "Company/stock.html", {})
    else:
        return render(request, "index.html", {})
