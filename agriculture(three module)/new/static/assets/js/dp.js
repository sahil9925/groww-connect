<script>
    // When the document is ready
    $(document).ready(function () {
        // Show the modal when the button with the id "openModalDP" is clicked
        $('#openModalDP').click(function () {
            $('#exampleModalCenterDP').modal('show');
        });

        // Hide the modal when the close button is clicked
        $('#exampleModalCenterDP .close').click(function () {
            $('#exampleModalCenterDP').modal('hide');
        });

        // Hide the modal when the overlay is clicked
        $(document).on('click', function (e) {
            if ($(e.target).is('.modal')) {
                $('#exampleModalCenterDP').modal('hide');
            }
        });

        // Prevent the modal from closing when clicking inside the modal content
        $('#exampleModalCenterDP .modal-body').click(function (e) {
            e.stopPropagation();
        });
    });
</script>