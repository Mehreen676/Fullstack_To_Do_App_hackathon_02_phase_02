/**
 * Skeleton component - Loading placeholder.
 *
 * Animated skeleton loader for better perceived performance.
 */

import React from "react";

export interface SkeletonProps {
  className?: string;
  variant?: "text" | "card" | "circle";
}

export default function Skeleton({
  className = "",
  variant = "text"
}: SkeletonProps) {
  const variantStyles = {
    text: "h-4 rounded",
    card: "h-32 rounded-lg",
    circle: "rounded-full"
  };

  return (
    <div
      className={`animate-pulse bg-gray-200 ${variantStyles[variant]} ${className}`}
    />
  );
}

/**
 * TaskCardSkeleton - Loading placeholder for TaskCard.
 */
export function TaskCardSkeleton() {
  return (
    <div className="bg-white border border-gray-200 rounded-lg p-6">
      <div className="flex items-start justify-between gap-4 mb-3">
        <Skeleton className="h-6 w-3/4" />
        <Skeleton className="h-6 w-20" />
      </div>
      <Skeleton className="h-4 w-full mb-2" />
      <Skeleton className="h-4 w-2/3 mb-4" />
      <div className="flex gap-2">
        <Skeleton className="h-6 w-16" />
        <Skeleton className="h-6 w-24" />
      </div>
    </div>
  );
}

/**
 * TaskListSkeleton - Loading placeholder for multiple tasks.
 */
export function TaskListSkeleton({ count = 6 }: { count?: number }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {Array.from({ length: count }).map((_, i) => (
        <TaskCardSkeleton key={i} />
      ))}
    </div>
  );
}
