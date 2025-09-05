getData();
function getData() {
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
      let updateBtn = "";
      for (var i = 0; i < response.length; i++) {
        if (response[i].rq_status === "PENDING") {
          updateBtn =
            '<td><div class="d-flex" style="justify-content: space-evenly;"><a href="javascript:void(0);" id="edit_row" title="Update" data-toggle="modal" data-target="#edit_modal" class="text-primary" onClick="getRowsUpdate();">Update </a></div></td>';
        }
        var j = i + 1;
        $("#tableData").append(
          "<tr><td>" +
            j +
            '</td><td style="display: none;">' +
            response[i].rq_id +
            "</td><td>" +
            response[i].rq_user_name +
            "</td><td>" +
            response[i].rq_product_name +
            "</td><td>" +
            response[i].rq_material_price +
            "</td><td>" +
            response[i].rq_new_price +
            "</td><td>" +
            response[i].rq_payment_status +
            "</td><td>" +
            response[i].rq_status +
            "</td><td>" +
            response[i].rq_razor_pay_id +
            "</td>" +
            updateBtn +
            "</tr>"
        );
      }
    },
    error: function (request, error) {
      console.error(error);
    },
    complete: function () {},
  });
}

$(document).on("click", "#btn_update", function () {
  const formData = new FormData();
  formData.append("id", $("#edit_id").val());
  formData.append(
    "csrfmiddlewaretoken",
    $("input[name=csrfmiddlewaretoken]").val()
  );

  $.ajax({
    beforeSend: function () {
      $(".btn .spinner-border").show();
      $("#btn_update").attr("disabled", true);
    },
    url: "/update/request/",
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    success: function (result) {
      alert("Product Sold successfully");
      location.reload();
      $("#edit_modal").modal("hide");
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

function getRowsUpdate() {
  $("#tableData tr").click(function () {
    var currentRow = $(this).closest("tr");
    var lclID = currentRow.find("td:eq(1)").text();

    $("#edit_id").val(lclID);
  });
}
