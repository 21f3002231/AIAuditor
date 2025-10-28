import { Component } from '@angular/core';
import { NgFor } from '@angular/common';

@Component({
  selector: 'app-reports',
  standalone: true,
  imports: [NgFor],
  templateUrl: './reports.html',
  styleUrls: ['./reports.css']
})
export class Reports {
  reports = [
    { id: 1, name: 'Accessibility Audit', status: 'Completed', date: '2025-10-05' },
    { id: 2, name: 'Content Compliance Check', status: 'In Progress', date: '2025-10-09' },
    { id: 3, name: 'SEO Metadata Review', status: 'Pending', date: '2025-10-10' }
  ];
}
