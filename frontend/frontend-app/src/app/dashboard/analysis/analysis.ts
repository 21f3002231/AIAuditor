import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { CommonModule, UpperCasePipe } from '@angular/common';

@Component({
  selector: 'app-analysis',
  templateUrl: './analysis.html',
  styleUrls: ['./analysis.css'],
  standalone: true,
  imports: [CommonModule]
})
export class AnalysisComponent implements OnInit {
  reports: any[] = [];

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadReports();
  }

  loadReports() {
  this.http.get('http://127.0.0.1:5000/api/analysis').subscribe({
    next: (data: any) => {
      console.log('✅ Analysis data received:', data);
      this.reports = data;
    },
    error: err => console.error('❌ Error loading reports:', err)
    
  });
}

}
