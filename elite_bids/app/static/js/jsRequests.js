function validateEmail(paramEmailID) {
  var filter = /^[0-9a-z.]+\@[a-z0-9]+\.[a-zA-z0-9]{2,4}$/;

  if (filter.test(paramEmailID)) {
    return true;
  } else {
    return false;
  }
}

$("#btn_add").click(function (e) {
  //verification

  // if ($("#txtPrice").val().trim().length < 1) {
  //   alert("Please Enter Price");
  //   $("#txtPrice").focus();
  //   return false;
  // }

  var formData = new FormData();
  formData.append("txtName", $("#txtName").val());
  formData.append("txtQty", $("#txtQty").val());
  formData.append("txtPrice", $("#txtPrice").val());
  formData.append("txtEmail", $("#txtEmail").val());
  formData.append("txtVendorName", $("#txtVendorName").val());
  formData.append("txtTotalPrice", $("#txtTotalPrice").text());
  formData.append("id", $("#id").val());
  formData.append(
    "csrfmiddlewaretoken",
    $("input[name=csrfmiddlewaretoken]").val()
  );
  formData.append("action", "add");

  $.ajax({
    beforeSend: function () {
      $(".btn .spinner-border").show();
      $("#btn_add").attr("disabled", true);
    },
    url: "/update/requests/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (result) {
      alert("Product Approved Successfully");
      location.reload();
      // table.ajax.reload();
      $("#add_modal").modal("hide");
    },
    error: function (request, error) {
      console.error(error);
    },
    complete: function () {
      $(".btn .spinner-border").hide();
      $("#btn_add").attr("disabled", false);
    },
  });
});
// var sl_no = 0;
// ADD Testimnials data Table (DONE)
$(document).ready(function () {
  getAdminData();
  //Delete work step
  $(document).on("click", "#btn_delete", function () {
    var formData = new FormData();
    formData.append("id", $("#delete_id").val());
    formData.append(
      "csrfmiddlewaretoken",
      $("input[name=csrfmiddlewaretoken]").val()
    );

    $.ajax({
      beforeSend: function () {
        $(".btn .spinner-border").show();
      },

      url: "/delete/product/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function () {
        alert("Product deleted succesfully");
        location.reload();
        table.ajax.reload();
        $("#delete_modal").modal("hide");
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {
        $(".btn .spinner-border").hide();
        // Reset Form
        //$("#view_field_form")[0].reset();
        $(".close").click();
      },
    });
  });

  $(document).on("click", "#add_user", function () {
    $("#txtName").val("");
    $("#filePhoto").val("");
    $("#txtWeight").val("");
    $("#txtRate").val("");
    $("#txtDesc").val("");
  });
});

function getAdminData() {
  var formData = new FormData();
  formData.append(
    "csrfmiddlewaretoken",
    $("input[name=csrfmiddlewaretoken]").val()
  );

  $.ajax({
    url: "/get_data/request/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (response) {
      $("#tableData tr:gt(0)").remove();
      for (var i = 0; i < response.length; i++) {
        var j = i + 1;
        $("#tableData").append(
          "<tr><td>" +
            j +
            '</td><td style="display: none;">' +
            response[i].rq_id +
            "</td><td>" +
            response[i].rq_vendor +
            "</td><td>" +
            response[i].rq_product +
            "</td><td>" +
            response[i].rq_total_quantity +
            "</td><td>" +
            response[i].rq_retail_price +
            "</td><td>" +
            response[i].rq_wholesale_price +
            '</td><td style="display: none;">' +
            response[i].rq_created_by +
            '</td><td class="text-danger">' +
            response[i].rq_request +
            '</td><td><button class=" btn btn-success" id="update_row" data-toggle="modal" data-target="#edit_modal"  onClick="getRowsUpdate();">Approve</button></td></tr>'
        );
      }
    },
    error: function (request, error) {
      console.error(error);
    },
    complete: function () {},
  });
}

function getProduct() {
  var formData = new FormData();
  formData.append(
    "csrfmiddlewaretoken",
    $("input[name=csrfmiddlewaretoken]").val()
  );

  $.ajax({
    url: "/get_data/product/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (response) {
      for (var i = 0; i < response.length; i++) {
        $("#selProduct").append(
          "<option value='" +
            response[i].ap_name +
            "'>" +
            response[i].ap_name +
            "</option>"
        );
      }
    },
    error: function (request, error) {
      console.error(error);
    },
    complete: function () {},
  });
}
getProduct();

function getRowsUpdate() {
  $("#tableData tr").click(function () {
    var currentRow = $(this).closest("tr");
    var lclID = currentRow.find("td:eq(1)").text();
    var lclVendorName = currentRow.find("td:eq(2)").text();
    var lclName = currentRow.find("td:eq(3)").text();
    var lclQty = currentRow.find("td:eq(4)").text();
    var lclPrice = currentRow.find("td:eq(6)").text();
    var lclVendorEmail = currentRow.find("td:eq(7)").text();

    // alert(lclID);
    $("#txtName").val(lclName);
    $("#txtQty").val(lclQty);

    $("#txtSingleProductPrice").text(lclPrice);
    $("#txtTotalPrice").text(lclPrice * lclQty);

    $("#txtEmail").val(lclVendorEmail);
    $("#txtVendorName").val(lclVendorName);
    $("#id").val(lclID);
  });
}

function handleChange(id) {
  var formData = new FormData();
  formData.append("id", id);
  formData.append("txtName", $("txtName").val());
  formData.append("txtQty", $("txtQty").val());

  formData.append(
    "csrfmiddlewaretoken",
    $("input[name=csrfmiddlewaretoken]").val()
  );

  $.ajax({
    url: "/update/requests/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (result) {
      alert("Request Approved Succesfully");
      location.reload();
      table.ajax.reload();
      $("#edit_modal").modal("hide");
    },
    error: function (request, error) {
      console.error(error);
    },
    complete: function () {},
  });
}
