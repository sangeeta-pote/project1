
getAdminData();

function getAdminData() {

  var formData = new FormData();
  formData.append("csrfmiddlewaretoken", $('input[name=csrfmiddlewaretoken]').val());

  $.ajax({

      url: "/get_data/company_product/",
      type: "POST",
      data: formData,
      processData: false,
      contentType: false,
      success: function (response) {
        $("#tableData tr:gt(0)").remove();
        var j = 1;
        for(var i = 0; i < response.length; i++) {
          var imgSub = response[i].ap_image.substring(8);
          if(response[i].ap_role == "Company") {
            $("#tableData").append('<tr><td>'+j+'</td><td style="display: none;">'+response[i].ap_id+'</td><td>'+response[i].ap_category+'</td><td>'+response[i].ap_sub_category+'</td><td><img src="'+imgSub+'" height="50" width="50"></td><td>'+response[i].ap_name+'</td><td>'+response[i].ap_retail_rate+'</td><td>'+response[i].ap_wholesale_rate+'</td><td>'+response[i].ap_total_quantity+'</td><td>'+response[i].ap_description+'</td></tr>');
            j++;
          }
        }
      },
      error: function (request, error) {
        console.error(error);
      },
      complete: function () {

      },
    });

}