
    function validateEmail(paramEmailID) {
      var filter = /^[0-9a-z.]+\@[a-z0-9]+\.[a-zA-z0-9]{2,4}$/;
      
      if (filter.test(paramEmailID)) {
        return true;
      } else {
        return false;
      }
    }

$("#btn_update").click(function (e) {
  //verification

  if ($("#txtAmount").val().trim().length < 1) {
    alert("Please Enter Pay Amount");
    $("#txtAmount").focus();
    return false;
  }

  var formData = new FormData();
  formData.append("txtAmount", $("#txtAmount").val());
  formData.append("id", $("#edit_id").val());
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

  $.ajax({
    beforeSend: function () {
      $(".btn .spinner-border").show();
      $("#btn_update").attr("disabled", true);
    },
    url: "/update/payment/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (result) {

        // alert("Amount Paid Successfully");
        // location.reload();
        // $("#add_modal").modal('hide');

        payment($("#txtAmount").val());
      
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

function getAdminData() {

  var formData = new FormData();
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

  $.ajax({

      url: "/get_data/payment/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (response) {
        $("#tableData tr:gt(0)").remove();
        for(var i = 0; i < response.length; i++) {
          var j = i + 1;
          $("#tableData").append('<tr><td>'+j+'</td><td style="display: none;">'+response[i].pm_id+'</td><td>'+response[i].pm_company+'</td><td>'+response[i].pm_total_amt+'</td><td>'+response[i].pm_balance_amt+'</td><td>'+response[i].pm_paid_amt+'</td><td><button class=" btn btn-success" id="update_row" data-toggle="modal" data-target="#edit_modal"  onClick="getRowsUpdate();">Pay</button></td></tr>');
        }
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {

      },
    });

}

getAdminData();

function getRowsUpdate() {
  $("#tableData tr").click(function() {
      var currentRow = $(this).closest("tr");
      var lclID = currentRow.find("td:eq(1)").text();

      $("#edit_id").val(lclID);

  });
}

    function payment(amount) {

           var totalAmount = amount;
           var options = {
           "key": "rzp_test_aKbqVbQ3Ciq9KZ",
           // rzp_live_fAt71isKlJSzhX
           "amount": (totalAmount*100), // 2000 paise = INR 20
           "name": "GARMENTS",
           "description": "Payment",
           // "image": "https://www.w3adda.com/wp-content/uploads/2019/07/w3a-fb-dp.png",
           // "image": "http://buddhapages.co.in/public/favicon.ico",
           "handler": function (response) {
            // alert(response.razorpay_payment_id);
            // submitRegDetails(response.razorpay_payment_id);
            alert("Payment Successful");
            window.location.href = '/payment/';

           },
           "prefill": {
               "contact": $("#txtMobileNo").val(),
               "email":   $("#txtEmail").val(),
           },
            
           "theme": {
               "color": "#4caf50"
           }
         };
         var rzp1 = new Razorpay(options);
         rzp1.open();
         // preventDefault();
         // });

       }