/**
 * Navigation component with links to main pages.
 */

"use client";

import { usePathname } from "next/navigation";
import Link from "next/link";

export default function Navigation() {
  const pathname = usePathname();

  const links = [
    { href: "/tasks", label: "My Tasks" },
    { href: "/tasks/new", label: "New Task" },
  ];

  return (
    <nav className="flex gap-6">
      {links.map((link) => {
        const isActive = pathname === link.href;

        return (
          <Link
            key={link.href}
            href={link.href}
            className={`text-sm font-medium transition-colors ${
              isActive
                ? "text-primary-600"
                : "text-gray-600 hover:text-primary-600"
            }`}
          >
            {link.label}
          </Link>
        );
      })}
    </nav>
  );
}
