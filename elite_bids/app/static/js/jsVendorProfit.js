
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

  if ($("#txtFromDate").val().trim().length < 1) {
    alert("Please Select From Date");
    $("#txtFromDate").focus();
    return false;
  }

  if ($("#txtToDate").val().trim().length < 1) {
    alert("Please Select To Date");
    $("#txtToDate").focus();
    return false;
  }

  var formData = new FormData();
  formData.append("txtFromDate", $("#txtFromDate").val());
  formData.append("txtToDate", $("#txtToDate").val());
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

  $.ajax({
    beforeSend: function () {
      $(".btn .spinner-border").show();
      // $("#btn_update").attr("disabled", true);
    },
    url: "/check_profit_vendor/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (response) {
      let lclProfit = 0;
      $("#tableData").empty();
      for(var i = 0; i < response.length; i++) {
        let j = i + 1;
        lclProfit = lclProfit + parseInt(response[i].ps_total_amt);
        $("#tableData").append('<tr><td>'+j+'</td> <td>'+response[i].ps_product_name+'</td> <td>'+response[i].ps_price+'</td><td>'+response[i].ps_weight+'</td><td>'+response[i].ps_total_amt+'</td><td>'+response[i].ps_date+'</td> </tr>');
      }

      $("#totalProfit").text("Total Profit : "+lclProfit);
    },
    error: function (request, error) {
      console.error(error);
    },
    complete: function () {
      $(".btn .spinner-border").hide();
      // $("#btn_add").attr("disabled", false);
    },
  });
});
