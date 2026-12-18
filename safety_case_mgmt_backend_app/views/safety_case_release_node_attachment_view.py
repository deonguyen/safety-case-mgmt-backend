from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from safety_case_mgmt_backend_app.models.safety_case_release_node_attachment import (
    SafetyCaseReleaseNodeAttachmentModel,
)
from safety_case_mgmt_backend_app.serializers.safety_case_release_node_attachment_serializer import (
    SafetyCaseReleaseNodeAttachmentSerializer,
)


class SafetyCaseReleaseNodeAttachmentViewSet(viewsets.ModelViewSet):
    """ViewSet for SafetyCaseReleaseNodeAttachment model."""

    queryset = SafetyCaseReleaseNodeAttachmentModel.objects.all()
    serializer_class = SafetyCaseReleaseNodeAttachmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["link"]
    ordering_fields = ["created_time", "id"]

    def get_queryset(self):
        """Optimize foreign key lookups if relation fields are present."""
        queryset = super().get_queryset()
        rel_fields = [
            field.name
            for field in SafetyCaseReleaseNodeAttachmentModel._meta.fields
            if field.is_relation
            and field.name in ["project", "safety_case_release_node", "node"]
        ]
        if rel_fields:
            queryset = queryset.select_related(*rel_fields)
        return queryset

    def _get_filter_kwargs(self, query_params):
        """Extract and resolve project_id and node_id filter parameters."""
        filter_kwargs = {}

        node_id = (
            query_params.get("node_id")
            or query_params.get("safety_case_release_node_id")
            or query_params.get("safety_case_release_node")
        )
        if node_id:
            if hasattr(SafetyCaseReleaseNodeAttachmentModel, "safety_case_release_node"):
                filter_kwargs["safety_case_release_node_id"] = node_id
            elif hasattr(SafetyCaseReleaseNodeAttachmentModel, "node"):
                filter_kwargs["node_id"] = node_id

        project_id = query_params.get("project_id") or query_params.get("project")
        if project_id:
            if hasattr(SafetyCaseReleaseNodeAttachmentModel, "project"):
                filter_kwargs["project_id"] = project_id
            elif hasattr(SafetyCaseReleaseNodeAttachmentModel, "safety_case_release_node"):
                filter_kwargs["safety_case_release_node__project_id"] = project_id
            elif hasattr(SafetyCaseReleaseNodeAttachmentModel, "node"):
                filter_kwargs["node__project_id"] = project_id

        for key, value in query_params.items():
            if key.endswith("_id") and key not in ["node_id", "project_id"] and value:
                filter_kwargs[key] = value

        return filter_kwargs

    def _normalize_attachment_data(self, data):
        """Map *_id fields to the foreign key field names expected by the serializer."""
        mutable_data = data.copy() if hasattr(data, "copy") else dict(data)

        if "node_id" in mutable_data:
            if hasattr(SafetyCaseReleaseNodeAttachmentModel, "safety_case_release_node"):
                mutable_data.setdefault("safety_case_release_node", mutable_data["node_id"])
            elif hasattr(SafetyCaseReleaseNodeAttachmentModel, "node"):
                mutable_data.setdefault("node", mutable_data["node_id"])

        for field in ["project", "safety_case_release_node", "node"]:
            field_id = f"{field}_id"
            if field_id in mutable_data:
                mutable_data[field] = mutable_data.get(field_id)

        return mutable_data

    def create(self, request, *args, **kwargs):
        try:
            mutable_data = self._normalize_attachment_data(request.data)
            serializer = self.get_serializer(data=mutable_data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as exc:
            error_detail = exc.detail if hasattr(exc, "detail") else str(exc)
            return Response({"error": error_detail}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        try:
            partial = kwargs.pop("partial", False)
            instance = self.get_object()
            mutable_data = self._normalize_attachment_data(request.data)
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

    @action(detail=False, methods=["get"], url_path="by_project_and_node")
    def by_project_and_node(self, request, *args, **kwargs):
        """Retrieve attachments filtered by project_id and node_id query parameters."""
        return self.list(request, *args, **kwargs)