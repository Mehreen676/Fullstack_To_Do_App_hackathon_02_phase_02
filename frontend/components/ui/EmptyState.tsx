/**
 * EmptyState component - Display when no data is available.
 *
 * Reusable component for showing empty states with optional action.
 */

import React from "react";
import Button from "./Button";

export interface EmptyStateProps {
  icon?: React.ReactNode;
  title: string;
  description?: string;
  actionLabel?: string;
  onAction?: () => void;
}

export default function EmptyState({
  icon,
  title,
  description,
  actionLabel,
  onAction
}: EmptyStateProps) {
  return (
    <div className="text-center py-12">
      {/* Icon */}
      {icon && (
        <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-gray-100 mb-4">
          {icon}
        </div>
      )}

      {/* Title */}
      <h3 className="text-lg font-medium text-gray-900 mb-1">{title}</h3>

      {/* Description */}
      {description && (
        <p className="text-sm text-gray-500 mb-6">{description}</p>
      )}

      {/* Action Button */}
      {actionLabel && onAction && (
        <Button variant="primary" onClick={onAction}>
          {actionLabel}
        </Button>
      )}
    </div>
  );
}
