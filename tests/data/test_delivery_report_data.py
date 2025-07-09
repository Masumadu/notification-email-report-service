class DeliveryTestData:
    @property
    def existing_delivery(self):
        return {
            "id": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
            "user_id": "83fec2a3-a0d7-4b7f-9c0f-caead7425dab",
            "email_id": "50fdd282-9eb8-496b-861d-c9f8ed58abfd",
            "batch_id": "ee123f55-6d21-4bd3-a207-070b0a2ea14d",
            "recipient": "example@example.com",
            "route": "server",
            "status": "successful",
            "is_final_status": False,
            "error": None,
            "comment": "1 sms sent!",
            "created_by": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
            "updated_by": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
        }

    @property
    def existing_report(self):
        return {
            "id": "89ff5774-2f25-4b8d-80be-684b15144134",
            "user_id": "89ff5774-2f25-4b8d-80be-684b15144134",
            "email_id": "50fdd282-9eb8-496b-861d-c9f8ed58abfd",
            "batch_id": "ee123f55-6d21-4bd3-a207-070b0a2ea14d",
            "success_count": 1,
            "failure_count": 0,
            "created_by": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
            "updated_by": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
        }

    @property
    def recipient_report(self):
        return {
            "user_id": "135a13e7-17c6-49b0-8dcd-0f5ab19f922d",
            "email_id": "563101f4-3f8b-4e6e-93fd-095ae238a6cc",
            "batch_id": "a5033cd9-61d3-45ad-8e2c-df94d3095e17",
            "route": "QuantumMailServer",
            "webhook_url": "string",
            "responses": [
                {
                    "recipient": "test@gmail.com",
                    "submit_date": "2024-12-13 13:59:28",
                    "status": "successful",
                    "comment": None,
                    "error": None,
                    "final_status": True,
                },
            ],
        }

    @property
    def existing_callback(self):
        return {
            "id": "c7ff5eaf-fc78-4658-946d-84b9a25b5999",
            "email_id": "50fdd282-9eb8-496b-861d-c9f8ed58abfd",
            "url": "http://localhost:8002/email/",
            "status_code": 404,
            "is_successful": False,
            "retry_count": 0,
            "error": None,
            "comment": None,
            "created_by": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
            "updated_by": "27d616dc-ae3c-4c7f-9e48-f9128b9c8e66",
        }

    @property
    def callback(self):
        return {
            "user_id": "135a13e7-17c6-49b0-8dcd-0f5ab19f922d",
            "email_id": "563101f4-3f8b-4e6e-93fd-095ae238a6cc",
            "url": "string",
            "recipient": "test@gmail.com",
            "status": 200,
            "comment": None,
            "error": None,
        }
