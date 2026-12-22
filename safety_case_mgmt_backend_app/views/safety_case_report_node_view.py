from django.db import transaction
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from safety_case_mgmt_backend_app.models.safety_case_report_node_model import (
    SafetyCaseReportNodeModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_report_node_serializer import (
    SafetyCaseReportNodeSerializer,
)


class SafetyCaseReportNodeViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReportNodeModel.objects.all().select_related(
        "level", "owner", "parent", "project", "safety_case_report", "status", "type"
    )
    serializer_class = SafetyCaseReportNodeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "name", "statement", "version"]
    ordering_fields = ["code", "name", "created_time"]

    def _normalize_node_data(self, data):
        """Map *_id fields to the foreign key field names expected by the serializer."""
        item = data.copy() if hasattr(data, "copy") else dict(data)
        for field in [
            "level",
            "owner",
            "parent",
            "project",
            "safety_case_report",
            "safety_case",
            "status",
            "type",
        ]:
            field_id = f"{field}_id"
            if field_id in item:
                item[field] = item.get(field_id)
        return item

    def create(self, request, *args, **kwargs):
        if isinstance(request.data, list):
            return self.bulk_create(request, *args, **kwargs)

        try:
            mutable_data = self._normalize_node_data(request.data)
            serializer = self.get_serializer(data=mutable_data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=["post"], url_path="bulk_create")
    def bulk_create(self, request, *args, **kwargs):
        try:
            data = request.data
            if isinstance(data, dict):
                data = data.get("nodes") or data.get("items") or data.get("data")

            if not isinstance(data, list):
                return Response(
                    {
                        "error": "Expected a list of items or an object containing a list under 'nodes', 'items', or 'data'."
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if not data:
                return Response(
                    {"error": "The list of nodes cannot be empty."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            normalized_data = [self._normalize_node_data(item) for item in data]
            serializer = self.get_serializer(data=normalized_data, many=True)
            serializer.is_valid(raise_exception=True)

            with transaction.atomic():
                self.perform_bulk_create(serializer)

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def perform_bulk_create(self, serializer):
        serializer.save()

    def update(self, request, *args, **kwargs):
        try:
            partial = kwargs.pop("partial", False)
            instance = self.get_object()

            mutable_data = request.data.copy()

            for field in [
                "level",
                "owner",
                "parent",
                "project",
                "safety_case_report",
                "safety_case",
                "status",
                "type",
            ]:
                field_id = f"{field}_id"
                if field_id in mutable_data:
                    mutable_data[field] = mutable_data.get(field_id)

            serializer = self.get_serializer(
                instance, data=mutable_data, partial=partial
            )
            serializer.is_valid(raise_exception=True)
            self.perform_update(serializer)

            if getattr(instance, "_prefetched_objects_cache", None):
                instance._prefetched_objects_cache = {}

            return Response(serializer.data)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            self.perform_destroy(instance)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def _get_filter_kwargs(self, query_params):
        """Extract and resolve filter parameters for all model properties."""
        filter_kwargs = {}
        model_field_names = {
            field.name for field in SafetyCaseReportNodeModel._meta.fields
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