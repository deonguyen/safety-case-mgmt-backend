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
    search_fields = [
        field.name
        for field in SafetyCaseReleaseNodeAttachmentModel._meta.fields
        if field.get_internal_type() in ["CharField", "TextField"]
        and field.name not in ["created_by", "modified_by"]
    ] or ["link"]
    ordering_fields = "__all__"

    def get_queryset(self):
        """Optimize foreign key lookups if relation fields are present."""
        queryset = super().get_queryset()
        rel_fields = [
            field.name
            for field in SafetyCaseReleaseNodeAttachmentModel._meta.fields
            if field.is_relation and field.name not in ["created_by", "modified_by"]
        ]
        if rel_fields:
            queryset = queryset.select_related(*rel_fields)
        return queryset

    def _get_filter_kwargs(self, query_params):
        """Extract and resolve filter parameters for all model properties."""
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

        model_field_names = {
            field.name for field in SafetyCaseReleaseNodeAttachmentModel._meta.fields
        }
        excluded_params = {
            "page",
            "page_size",
            "ordering",
            "search",
            "node",
            "node_id",
            "safety_case_release_node",
            "safety_case_release_node_id",
            "project",
            "project_id",
        }
        for key, value in query_params.items():
            if not value or key in excluded_params:
                continue
            if key in model_field_names:
                filter_kwargs[key] = value
            elif key.endswith("_id") and (
                key in model_field_names or key[:-3] in model_field_names
            ):
                filter_kwargs[key] = value

        return filter_kwargs

    def _normalize_attachment_data(self, data):
        """Map relation fields and *_id keys bi-directionally for serializer compatibility."""
        mutable_data = data.copy() if hasattr(data, "copy") else dict(data)

        if "node_id" in mutable_data:
            if hasattr(SafetyCaseReleaseNodeAttachmentModel, "safety_case_release_node"):
                mutable_data.setdefault("safety_case_release_node", mutable_data["node_id"])
                mutable_data.setdefault("safety_case_release_node_id", mutable_data["node_id"])
            elif hasattr(SafetyCaseReleaseNodeAttachmentModel, "node"):
                mutable_data.setdefault("node", mutable_data["node_id"])
                mutable_data.setdefault("node_id", mutable_data["node_id"])

        rel_fields = [
            field.name
            for field in SafetyCaseReleaseNodeAttachmentModel._meta.fields
            if field.is_relation and field.name not in ["created_by", "modified_by"]
        ]
        for field in rel_fields:
            field_id = f"{field}_id"
            if field_id in mutable_data and field not in mutable_data:
                mutable_data[field] = mutable_data[field_id]
            elif field in mutable_data and field_id not in mutable_data:
                mutable_data[field_id] = mutable_data[field]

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

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user, modified_by=user)

    def partial_update(self, request, *args, **kwargs):
        """Handle partial updates (PATCH) of new or existing properties."""
        kwargs["partial"] = True
        return self.update(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        try:
            partial = kwargs.pop("partial", request.method == "PATCH")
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

    def perform_update(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(modified_by=user)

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