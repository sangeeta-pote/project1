from django.db import models

# Create your models here.


class AdminMaster(models.Model):
    ad_id = models.AutoField(primary_key=True, unique=True)
    ad_name = models.CharField(max_length=100)
    ad_mobile = models.CharField(max_length=100)
    ad_email = models.CharField(max_length=100)
    ad_password = models.CharField(max_length=100)
    ad_role = models.CharField(max_length=100)
    ad_status = models.CharField(max_length=100)
    ad_created_by = models.CharField(max_length=100)


class Product(models.Model):
    ap_id = models.AutoField(primary_key=True, unique=True)
    ap_category = models.CharField(max_length=100)
    ap_sub_category = models.CharField(max_length=100)
    ap_image = models.ImageField(upload_to="app/static/media/products/")
    ap_name = models.CharField(max_length=100)
    ap_retail_rate = models.CharField(max_length=100)
    ap_wholesale_rate = models.CharField(max_length=100)
    ap_description = models.CharField(max_length=100)
    ap_total_quantity = models.CharField(max_length=100)
    ap_request = models.CharField(max_length=100)
    ap_request_quantity = models.CharField(max_length=100)
    ap_status = models.CharField(max_length=100)
    ap_role = models.CharField(max_length=100)
    ap_created_by = models.CharField(max_length=100)
    ap_created_name = models.CharField(max_length=100)


class Vendor(models.Model):
    vd_id = models.AutoField(primary_key=True, unique=True)
    vd_shop_name = models.CharField(max_length=100)
    vd_name = models.CharField(max_length=100)
    vd_mobile = models.CharField(max_length=100)
    vd_email = models.CharField(max_length=100)
    vd_password = models.CharField(max_length=100)
    vd_role = models.CharField(max_length=100)
    vd_status = models.CharField(max_length=100)
    vd_created_by = models.CharField(max_length=100)


class Company(models.Model):
    wh_id = models.AutoField(primary_key=True, unique=True)
    wh_shop_name = models.CharField(max_length=100)
    wh_name = models.CharField(max_length=100)
    wh_mobile = models.CharField(max_length=100)
    wh_email = models.CharField(max_length=100)
    wh_password = models.CharField(max_length=100)
    wh_role = models.CharField(max_length=100)
    wh_status = models.CharField(max_length=100)
    wh_created_by = models.CharField(max_length=100)


class Category(models.Model):
    ca_id = models.AutoField(primary_key=True, unique=True)
    ca_name = models.CharField(max_length=100)
    ca_status = models.CharField(max_length=100)
    ca_created_by = models.CharField(max_length=100)


class SubCategory(models.Model):
    sc_id = models.AutoField(primary_key=True, unique=True)
    sc_category = models.CharField(max_length=100)
    sc_name = models.CharField(max_length=100)
    sc_status = models.CharField(max_length=100)
    sc_created_by = models.CharField(max_length=100)


class Blog(models.Model):
    bl_id = models.AutoField(primary_key=True, unique=True)
    bl_image = models.ImageField(upload_to="app/static/media/blog/")
    bl_title = models.CharField(max_length=100)
    bl_content = models.CharField(max_length=100)
    bl_date = models.CharField(max_length=100)
    bl_status = models.CharField(max_length=100)
    bl_created_by = models.CharField(max_length=100)


class Order(models.Model):
    or_id = models.AutoField(primary_key=True, unique=True)
    or_name = models.CharField(max_length=100)
    or_weight = models.CharField(max_length=100, default="")
    or_rate = models.CharField(max_length=100, default="")
    or_total_amount = models.CharField(max_length=100)
    or_address = models.CharField(max_length=100)
    or_ordered_by = models.CharField(max_length=100)
    or_date = models.CharField(max_length=100)
    or_transaction_id = models.CharField(max_length=100)
    or_status = models.CharField(max_length=100)
    or_created_by = models.CharField(max_length=100)


class Shipping(models.Model):
    sh_id = models.AutoField(primary_key=True, unique=True)
    sh_shipping_status = models.CharField(max_length=100)
    sh_ordered_by = models.CharField(max_length=100)
    sh_status = models.CharField(max_length=100)
    sh_created_by = models.CharField(max_length=100)


class Cart(models.Model):
    ct_id = models.AutoField(primary_key=True, unique=True)
    ct_name = models.CharField(max_length=100)
    ct_image = models.CharField(max_length=100)
    ct_weight = models.CharField(max_length=100)
    ct_price = models.CharField(max_length=100)
    ct_total_amount = models.IntegerField()
    ct_ordered_by = models.CharField(max_length=100)
    ct_status = models.CharField(max_length=100)
    ct_created_by = models.CharField(max_length=100)


class Review(models.Model):
    rv_id = models.AutoField(primary_key=True, unique=True)
    rv_ap_id = models.CharField(max_length=100)
    rv_name = models.CharField(max_length=100)
    rv_email = models.CharField(max_length=100)
    rv_message = models.CharField(max_length=100)
    rv_status = models.CharField(max_length=100)


class Register(models.Model):
    rg_id = models.AutoField(primary_key=True, unique=True)
    rg_name = models.CharField(max_length=100)
    rg_mobile = models.CharField(max_length=100)
    rg_email = models.CharField(max_length=100)
    rg_password = models.CharField(max_length=100)
    rg_address = models.CharField(max_length=100)
    rg_status = models.CharField(max_length=100)


class Contact(models.Model):
    cn_id = models.AutoField(primary_key=True, unique=True)
    cn_name = models.CharField(max_length=100)
    cn_email = models.CharField(max_length=100)
    cn_subject = models.CharField(max_length=100)
    cn_message = models.CharField(max_length=100)
    cn_status = models.CharField(max_length=100)
    cn_created_by = models.CharField(max_length=100)


class Request(models.Model):
    rq_id = models.AutoField(primary_key=True, unique=True)
    rq_user_name = models.CharField(max_length=100, default="")
    rq_image = models.CharField(max_length=100, default="")
    rq_product_name = models.CharField(max_length=100, default="")
    rq_material_price = models.CharField(max_length=100, default="")
    rq_new_price = models.CharField(max_length=100, default="")
    rq_qty = models.CharField(max_length=100, default="")
    rq_status = models.CharField(max_length=100, default="PENDING")
    rq_payment_status = models.CharField(max_length=100, default="PENDING")
    rq_razor_pay_id = models.CharField(max_length=100, default="")
    rq_ordered_by = models.CharField(max_length=100, default="")
    rq_created_by = models.CharField(max_length=100)


class Payment(models.Model):
    pm_id = models.AutoField(primary_key=True, unique=True)
    pm_company = models.CharField(max_length=100)
    pm_vendor = models.CharField(max_length=100)
    pm_total_amt = models.CharField(max_length=100)
    pm_balance_amt = models.CharField(max_length=100)
    pm_paid_amt = models.CharField(max_length=100)
    pm_date = models.CharField(max_length=100, default="")
    pm_status = models.CharField(max_length=100)
    pm_created_by = models.CharField(max_length=100)
    pm_company_mail = models.CharField(max_length=100)


class PurchasedProducts(models.Model):
    ps_id = models.AutoField(primary_key=True, unique=True)
    ps_or_id = models.CharField(max_length=100)
    ps_product_name = models.CharField(max_length=100)
    ps_image = models.CharField(max_length=100)
    ps_weight = models.CharField(max_length=100)
    ps_price = models.CharField(max_length=100)
    ps_total_amt = models.CharField(max_length=100)
    ps_date = models.CharField(max_length=100)
    ps_status = models.CharField(max_length=100)
    ps_user_name = models.CharField(max_length=100)
    ps_user_email = models.CharField(max_length=100)
    ps_vendor_email = models.CharField(max_length=100)
