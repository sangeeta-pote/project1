
    function validateEmail(paramEmailID) {
      var filter = /^[0-9a-z.]+\@[a-z0-9]+\.[a-zA-z0-9]{2,4}$/;
      
      if (filter.test(paramEmailID)) {
        return true;
      } else {
        return false;
      }
    }

    function isNumberKey(evt) {
        var charCode = (evt.which) ? evt.which : event.keyCode;
        if (charCode > 31 && (charCode < 48 || charCode > 57)) {
            return false;
        }
        return true;
      }

    

$("#btn_add").click(function (e) {
  //verification

  if ($("#selCategory").val().trim().length < 1) {
    alert("Please Select Category");
    $("#selCategory").focus();
    return false;
  }

  if ($("#selSubCategory").val().trim().length < 1) {
    alert("Please Select Sub Category");
    $("#selSubCategory").focus();
    return false;
  }

  if ($("#filePhoto").val().trim().length < 1) {
    alert("Please Select Photo");
    $("#filePhoto").focus();
    return false;
  }


  if ($("#txtName").val().trim().length < 1) {
    alert("Please Enter Name");
    $("#txtName").focus();
    return false;
  }

  if ($("#txtRetailRate").val().trim().length < 1) {
    alert("Please Enter Retail Price");
    $("#txtRetailRate").focus();
    return false;
  }

  if ($("#txtWholesaleRate").val().trim().length < 1) {
    alert("Please Enter Wholesale Price");
    $("#txtWholesaleRate").focus();
    return false;
  }

  if ($("#txtDesc").val().trim().length < 1) {
    alert("Please Enter Description");
    $("#txtDesc").focus();
    return false;
  }
   if ($("#txtTotalQuantity").val().trim().length < 1) {
    alert("Please Enter Total Quantity");
    $("#txtTotalQuantity").focus();
    return false;
  }

  var formData = new FormData();

  var lclFile = document.getElementById("filePhoto");
  lclFile1 = lclFile.files[0];
  formData.append("filePhoto", lclFile1);
  
  formData.append("selCategory", $("#selCategory").val());
  formData.append("selSubCategory", $("#selSubCategory").val());
  formData.append("txtName", $("#txtName").val());
  formData.append("txtRetailRate", $("#txtRetailRate").val());
  formData.append("txtWholesaleRate", $("#txtWholesaleRate").val());
  formData.append("txtDesc", $("#txtDesc").val());
  formData.append("txtTotalQuantity", $("#txtTotalQuantity").val());
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());
  formData.append("action", "add");

  // var table = $("#tableData").DataTable();

  $.ajax({
    beforeSend: function () {
      $(".btn .spinner-border").show();
      $("#btn_add").attr("disabled", true);
    },
    url: "/add/product/",
    type: "POST",
    // headers: {'X-CSRFToken': '{{ csrf_token }}'},
    data: formData,
    processData: false,
    contentType: false,
    success: function (result) {

        alert("Product Added Successfully");
        location.reload();
        // table.ajax.reload();
        $("#add_modal").modal('hide');
      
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

  // $(window).on("load", function () {
    // alert("Hello");
    getAdminData();
  // });

  // $.fn.dataTableExt.errMode = 'ignore';
  // //show data
  // var table = $("#tableData").DataTable();

  //   table.on( 'draw.dt', function () {
  //   var PageInfo = $('#tableData').DataTable().page.info();
  //        table.column(0, { page: 'current' }).nodes().each( function (cell, i) {
  //           cell.innerHTML = i + 1;
  //       });
  //   });

  //Edit modal submit click
  $(document).on("click", "#btn_update", function () {

    if ($("#selCategory1").val().trim().length < 1) {
      alert("Please Select Category");
      $("#selCategory1").focus();
      return false;
    }

    if ($("#selSubCategory1").val().trim().length < 1) {
      alert("Please Select Sub Category");
      $("#selSubCategory1").focus();
      return false;
    }

    if ($("#txtName1").val().trim().length < 1) {
      alert("Please Enter Name");
      $("#txtName1").focus();
      return false;
    }

    if ($("#txtRetailRate1").val().trim().length < 1) {
      alert("Please Enter Retail Price");
      $("#txtRetailRate1").focus();
      return false;
    }

    if ($("#txtWholesaleRate1").val().trim().length < 1) {
      alert("Please Enter Wholesale Price");
      $("#txtWholesaleRate1").focus();
      return false;
    }

    if ($("#txtDesc1").val().trim().length < 1) {
      alert("Please Enter Description");
      $("#txtDesc1").focus();
      return false;
    }

     if ($("#txtTotalQuantity1").val().trim().length < 1) {
      alert("Please Enter Total Quantity");
      $("#txtTotalQuantity1").focus();
      return false;
    }
    
    var formData = new FormData()
    formData.append("selCategory1", $("#selCategory1").val());
    formData.append("selSubCategory1", $("#selSubCategory1").val());
    formData.append("txtName1", $("#txtName1").val());
    formData.append("txtRetailRate1", $("#txtRetailRate1").val());
    formData.append("txtWholesaleRate1", $("#txtWholesaleRate1").val());
    formData.append("txtDesc1", $("#txtDesc1").val());
    formData.append("txtTotalQuantity1", $("#txtTotalQuantity1").val());
    formData.append("id", $("#edit_id").val());
    formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

    // var table = $("#tableData").DataTable();

    $.ajax({
      beforeSend: function () {
        $(".btn .spinner-border").show();
        $("#btn_update").attr("disabled", true);
      },
      url: "/update/product/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (result) {
        alert("Product Details Updated Succesfully");
        location.reload();
        // table.ajax.reload();
        $("#edit_modal").modal('hide');
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {
        $(".btn .spinner-border").hide();
        $("#btn_update").attr("disabled", false);
      },
    });
  });

  //Delete work step
  $(document).on("click", "#btn_delete", function () {

    var formData = new FormData();
    formData.append("id", $("#delete_id").val());
    formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

    // var table = $("#tableData").DataTable();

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
        $("#delete_modal").modal('hide');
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

    $("#txtName").val('');
    $("#filePhoto").val('');
    $("#txtWeight").val('');
    $("#txtRate").val('');
    $("#txtDesc").val('');

  });
});

function getAdminData() {

  var formData = new FormData();
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

  $.ajax({

      url: "/get_data/product/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (response) {
        $("#tableData tr:gt(0)").remove();
        for(var i = 0; i < response.length; i++) {
          var j = i + 1;
          $("#tableData").append('<tr><td>'+j+'</td><td style="display: none;">'+response[i].ap_id+'</td><td>'+response[i].ap_category+'</td><td>'+response[i].ap_sub_category+'</td><td>'+response[i].ap_image+'</td><td>'+response[i].ap_name+'</td><td>'+response[i].ap_retail_rate+'</td><td>'+response[i].ap_total_quantity+'</td><td>'+response[i].ap_description+'</td><td><div class="d-flex" style="justify-content: space-evenly;"><a href="javascript:void(0);" id="edit_row" title="View/Edit" data-toggle="modal" data-target="#edit_modal" class="text-primary" onClick="getRowsUpdate();">Edit</a><a href="javascript:void(0);" title="Delete" data-toggle="modal" data-target="#delete_modal" class="text-danger" id="delete_row" onClick="getRowsDelete();">Delete</a></div></td></tr>');
        }
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {

      },
    });

}

function getCategory() {

  var formData = new FormData();
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());
  
  $.ajax({

      url: "/get_data/category/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (response) {
        for(var i = 0; i < response.length; i++) {
          $("#selCategory").append("<option value='"+response[i].ca_name+"'>"+response[i].ca_name+"</option>");
          $("#selCategory1").append("<option value='"+response[i].ca_name+"'>"+response[i].ca_name+"</option>");
        }
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {

      },
    });

}
getCategory();

$("#selCategory").change(function() {

  // alert($("#selShopCity").val());
  var formData = new FormData();
  formData.append("selCategory", $("#selCategory").val());
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());
  
  $.ajax({

      url: "/get_sub_Category/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (response) {
        $("#selSubCategory").empty();
        $("#selSubCategory").append("<option value=''>Please Select Sub Category</option>");
        for(var i = 0; i < response.length; i++) {
          $("#selSubCategory").append("<option value='"+response[i].sc_name+"'>"+response[i].sc_name+"</option>");

        }
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {

      },
    });

});

$("#selCategory1").change(function() {

  // alert($("#selShopCity").val());
  var formData = new FormData();
  formData.append("selCategory1", $("#selCategory1").val());
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());
  
  $.ajax({

      url: "/get_sub_Category/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (response) {
        $("#selSubCategory1").empty();
        $("#selSubCategory1").append("<option value=''>Please Select Sub Category</option>");
        for(var i = 0; i < response.length; i++) {
          $("#selSubCategory").append("<option value='"+response[i].sc_name+"'>"+response[i].sc_name+"</option>");

        }
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {

      },
    });

});


function getRowsUpdate() {
  $("#tableData tr").click(function() {
      var currentRow = $(this).closest("tr");
      var lclID = currentRow.find("td:eq(1)").text();
      var lclCategory = currentRow.find("td:eq(2)").text();
      var lclSubCategory = currentRow.find("td:eq(3)").text();
      var lclName = currentRow.find("td:eq(5)").text();
      var lclRetailPrice = currentRow.find("td:eq(6)").text();
      var lclWholesalePrice = currentRow.find("td:eq(7)").text();
      var lclTotalQuantity = currentRow.find("td:eq(8)").text();
      var lclDesc = currentRow.find("td:eq(9)").text();

      // alert(lclType);
      // $("#imgURL1").val(lclImage);
      $("#selCategory1").val(lclCategory);
      $("#selSubCategory1").append('<option value="'+lclSubCategory+'">'+lclSubCategory+'</option>');
      $("#txtName1").val(lclName);
      $("#txtRetailRate1").val(lclRetailPrice);
      $("#txtWholesaleRate1").val(lclWholesalePrice);
      $("#txtTotalQuantity1").val(lclTotalQuantity);
      $("#txtDesc1").val(lclDesc);
      $("#edit_id").val(lclID);

  });
}


function getRowsDelete() {
  $("#tableData tr").click(function() {
      var currentRow = $(this).closest("tr");
      var lclID = currentRow.find("td:eq(1)").text();
      // alert(lclID);
      $("#delete_id").val(lclID);

  });
}