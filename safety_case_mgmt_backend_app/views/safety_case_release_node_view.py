from django.db import transaction
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from safety_case_mgmt_backend_app.models.safety_case_release_node_model import (
    SafetyCaseReleaseNodeModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_release_node_serializer import (
    SafetyCaseReleaseNodeSerializer,
)


class SafetyCaseReleaseNodeViewSet(viewsets.ModelViewSet):
    queryset = SafetyCaseReleaseNodeModel.objects.all().select_related(
        "level",
        "owner",
        "parent",
        "project",
        "safety_case",
        "safety_case_release",
        "safety_case_report",
        "safety_case_report_node",
        "status",
        "type",
    )
    serializer_class = SafetyCaseReleaseNodeSerializer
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
            "safety_case",
            "safety_case_release",
            "safety_case_report",
            "safety_case_report_node",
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
                "safety_case",
                "safety_case_release",
                "safety_case_report",
                "safety_case_report_node",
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

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.filter_queryset(self.get_queryset())

            id_filters = {
                key: value
                for key, value in request.query_params.items()
                if key.endswith("_id") and value
            }
            if id_filters:
                queryset = queryset.filter(**id_filters)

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