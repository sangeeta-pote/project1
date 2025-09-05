"""project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path("index/", views.openLogin, name="login"),
    path("", views.openLogin, name="login"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="login"),
    path("admin_master/", views.adminMaster, name="admin_master"),
    path("add/admin_master/", views.add, name="admin_master"),
    path("update/admin_master/", views.update, name="admin_master"),
    path("delete/admin_master/", views.delete, name="admin_master"),
    path("get_data/admin_master/", views.getData, name="admin_master"),
    path("vendor/", views.vendor, name="vendor"),
    path("add/vendor/", views.addVendor, name="vendor"),
    path("update/vendor/", views.updateVendor, name="vendor"),
    path("delete/vendor/", views.deleteVendor, name="vendor"),
    path("get_data/vendor/", views.getVendorData, name="vendor"),
    path("company/", views.company, name="company"),
    path("add/company/", views.addCompany, name="company"),
    path("update/company/", views.updateCompany, name="company"),
    path("delete/company/", views.deleteCompany, name="company"),
    path("get_data/company/", views.getCompanyData, name="company"),
    path("payment/", views.payment, name="payment"),
    path("update/payment/", views.updatePayment, name="payment"),
    path("get_data/payment/", views.getPayment, name="payment"),
    path("categories/", views.categories, name="categories"),
    path("add/category/", views.addCategory, name="category"),
    path("update/category/", views.updateCategory, name="category"),
    path("delete/category/", views.deleteCategory, name="category"),
    path("get_data/category/", views.getCategoryData, name="category"),
    path("sub_categories/", views.subCategories, name="sub_categories"),
    path("add/sub_category/", views.addSubCategory, name="sub_category"),
    path("update/sub_category/", views.updateSubCategory, name="category"),
    path("delete/sub_category/", views.deleteSubCategory, name="category"),
    path("get_data/sub_category/", views.getSubCategoryData, name="category"),
    path("company_product/", views.companyProduct, name="company_product"),
    path(
        "get_data/company_product/", views.getCompanyProductData, name="company_product"
    ),
    path("company_payment/", views.companyPayment, name="company_payment"),
    path("get_data/company_payment/", views.getCompanyPayment, name="company_payment"),
    path("product/", views.product, name="product"),
    path("add/product/", views.addProduct, name="product"),
    path("update/product/", views.updateProduct, name="product"),
    path("delete/product/", views.deleteProduct, name="product"),
    path("get_data/product/", views.getProductData, name="product"),
    path("request/", views.request, name="request"),
    path("request/product/", views.addRequestProduct, name="requests"),
    path("get_data/request/", views.getRequestData, name="request"),
    path("update/request/", views.updateRequest, name="request"),
    path("requests/", views.requests, name="requests"),
    path("update/requests/", views.updateRequests, name="requests"),
    path("order/", views.order, name="order"),
    path("get_data/order/", views.getOrderData, name="order"),
    path("blog/", views.blog, name="blog"),
    path("add/blog/", views.addBlog, name="blog"),
    path("update/blog/", views.updateBlog, name="blog"),
    path("delete/blog/", views.deleteBlog, name="blog"),
    path("get_data/blog/", views.getBlogData, name="blog"),
    path("stock/", views.stock, name="stock"),
    path("contact_details/", views.contactDetails, name="contact_details"),
    path(
        "get_data/contact_details/", views.getcontactDetailsData, name="contact_details"
    ),
    path("delete/contact_details/", views.deleteContact, name="contact_details"),
    path("get_sub_Category/", views.getSubCategory, name="product"),
    path("order/", views.order, name="order"),
    path("get_data/order/", views.getOrderData, name="order"),
    # web url starts
    path("web_index/", views.webIndex, name="web_index"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("web_contact/", views.webContact, name="web_contact"),
    path("my_requests/", views.webMyRequests, name="web_contact"),
    path("checkout/", views.checkout, name="checkout"),
    path("shop/", views.shop, name="shop"),
    path("web_blog/", views.webBlog, name="blog"),
    path("blog_detail/", views.blogDetail, name="blog_detail"),
    path("get_data/blog_detail/", views.getBlogDetailData, name="blog_detail"),
    path("product_detail/", views.productDetail, name="product_detail"),
    path("payment/", views.payment, name="payment"),
    path("pay_success/", views.paymentSuccess, name="payment"),
    path("cart/", views.cart, name="cart"),
    path("add_cart/", views.addCart, name="cart"),
    path("add_request/", views.addRequest, name="cart"),
    path("get_cart/", views.getCart, name="cart"),
    path("get_my_requests/", views.getMyRequests, name="cart"),
    path("update_payment_status/", views.updatePaymentStatus, name="cart"),
    path("checkout/payment/", views.checkoutPayment, name="payment"),
    path("check_checkout/", views.checkCheckout, name="payment"),
    path("get_buy_now_url/", views.getBuyNowURL, name="payment"),
    path("get_categories/", views.getHomeCategories, name="home"),
    path("get_products/", views.getHomeProducts, name="home"),
    path("get_single_item/", views.getSingleItem, name="home"),
    path("submit_review/", views.submitReview, name="home"),
    path("get_review/", views.getReview, name="home"),
    path("register/", views.register, name="home"),
    path("add_register/", views.newRegister, name="home"),
    path("web_login/", views.loginWeb, name="web_login"),
    path("web_login1/", views.webLogin, name="web_login"),
    path("cancel_item/", views.cancelItem, name="home"),
    path("user_order_details/", views.userOrderDetails, name="user_order_details"),
    path(
        "get_user_order_details/",
        views.getUserOrderDetails,
        name="get_user_order_details",
    ),
    path("vendor_profit/", views.vendor_profit, name="vendor_profit"),
    path("check_profit_vendor/", views.checkProfitVendor, name="check_profit_vendor"),
    path("company_profit/", views.company_profit, name="company_profit"),
    path(
        "check_profit_company/", views.checkProfitCompany, name="check_profit_company"
    ),
]
