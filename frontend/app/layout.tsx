import type { Metadata } from "next";
import "../styles/globals.css";

export const metadata: Metadata = {
  title: "Todo App - Task Management",
  description: "Multi-user todo task management application with JWT authentication",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased min-h-screen bg-gray-50">
        {children}
      </body>
    </html>
  );
}
