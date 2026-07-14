"use client";

import React from "react";
import { twMerge } from "tailwind-merge";

interface TableColumn<T> {
  header: string;
  accessor: keyof T | ((row: T) => React.ReactNode);
  className?: string;
}

interface TableProps<T> {
  columns: TableColumn<T>[];
  data: T[];
  onRowClick?: (row: T) => void;
  className?: string;
}

export function Table<T extends { id: string | number }>({
  columns,
  data,
  onRowClick,
  className,
}: TableProps<T>) {
  return (
    <div className={twMerge("w-full overflow-x-auto rounded-xl border border-white/10 glass-panel p-2", className)}>
      <table className="w-full text-left border-collapse text-xs md:text-sm">
        <thead>
          <tr className="border-b border-white/10 text-neutral-light/75">
            {columns.map((col, index) => (
              <th key={index} className={twMerge("px-4 py-3 font-semibold", col.className)}>
                {col.header}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-white/5">
          {data.map((row) => (
            <tr
              key={row.id}
              onClick={() => onRowClick && onRowClick(row)}
              className={twMerge(
                "hover:bg-white/5 transition-colors text-white/90",
                onRowClick && "cursor-pointer"
              )}
            >
              {columns.map((col, colIndex) => {
                const cellValue =
                  typeof col.accessor === "function"
                    ? col.accessor(row)
                    : (row[col.accessor] as React.ReactNode);
                return (
                  <td key={colIndex} className={twMerge("px-4 py-3.5", col.className)}>
                    {cellValue}
                  </td>
                );
              })}
            </tr>
          ))}
          {data.length === 0 && (
            <tr>
              <td colSpan={columns.length} className="px-4 py-8 text-center text-neutral/60">
                No entries available.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
