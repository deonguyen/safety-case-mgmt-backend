from rest_framework import filters, permissions, status, viewsets
from rest_framework.response import Response
from safety_case_mgmt_backend_app.models.safety_case_report_node_history_model import (
    SafetyCaseReportNodeHistoryModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_history_serializer import (
    SafetyCaseReportNodeHistorySerializer,
)


class SafetyCaseReportNodeHistoryViewSet(viewsets.ModelViewSet):
    """API endpoint for Safety Case Report Node History records."""

    queryset = SafetyCaseReportNodeHistoryModel.objects.all().order_by("-id")
    serializer_class = SafetyCaseReportNodeHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        field.name
        for field in SafetyCaseReportNodeHistoryModel._meta.fields
        if field.get_internal_type() in ["CharField", "TextField"]
        and field.name not in ["created_by", "modified_by"]
    ]
    ordering_fields = "__all__"

    def get_queryset(self):
        """Optimize foreign key lookups if relation fields are present."""
        queryset = super().get_queryset()
        rel_fields = [
            field.name
            for field in SafetyCaseReportNodeHistoryModel._meta.fields
            if field.is_relation and field.name not in ["created_by", "modified_by"]
        ]
        if rel_fields:
            queryset = queryset.select_related(*rel_fields)
        return queryset

    def _get_filter_kwargs(self, query_params):
        """Extract and resolve filter parameters for all model properties."""
        filter_kwargs = {}
        model_field_names = {
            field.name for field in SafetyCaseReportNodeHistoryModel._meta.fields
        }
        excluded_params = {
            "page",
            "page_size",
            "ordering",
            "search",
        }
        for key, value in query_params.items():
            if not value or key in excluded_params:
                continue
            if value.lower() in ["null", "none"]:
                clean_key = key[:-3] if key.endswith("_id") else key
                if clean_key in model_field_names:
                    filter_kwargs[f"{clean_key}__isnull"] = True
                    continue
            if key.endswith("__isnull") and key[:-8] in model_field_names:
                filter_kwargs[key] = value.lower() in ["true", "1"]
            elif key in model_field_names:
                filter_kwargs[key] = value
            elif key.endswith("_id") and (
                key in model_field_names or key[:-3] in model_field_names
            ):
                filter_kwargs[key] = value

        return filter_kwargs

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.filter_queryset(self.get_queryset())
            filter_kwargs = self._get_filter_kwargs(request.query_params)
            if filter_kwargs:
                queryset = queryset.filter(**filter_kwargs)

            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)

            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance)
            return Response(serializer.data)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)