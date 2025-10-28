import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { RouterModule } from '@angular/router';
import { environment } from '../../../environments/environment';

interface Website {
  id: number;
  name: string;
  url: string;
  sop?: string;
  datetime?: string;      // 👈 already exists, keep optional
  created_at?: string;    // 👈 add this line
  analysis?: any;
}


@Component({
  selector: 'app-sources',
  standalone: true,
  templateUrl: './sources.html',
  styleUrls: ['./sources.css'],
  imports: [CommonModule, FormsModule, HttpClientModule, RouterModule],
})
export class Sources {
  websites: Website[] = [];
  name = '';
  url = '';
  sop = '';

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadWebsites();
  }

  loadWebsites() {
    this.http.get<Website[]>(`${environment.backendBaseUrl}/api/websites`)
      .subscribe({
        next: (res) => {
          console.log('Loaded websites:', res);
          this.websites = res || [];
        },
        error: (err) => console.error('Error loading websites:', err)
      });
  }

  addWebsite() {
    if (!this.name || !this.url) return alert('Name and URL required');

    this.http.post(`${environment.backendBaseUrl}/api/websites`, {
      name: this.name,
      url: this.url,
      sop: this.sop
    }).subscribe({
      next: () => {
        this.name = '';
        this.url = '';
        this.sop = '';
        this.loadWebsites();
      },
      error: (err) => console.error('Error adding website:', err)
    });
  }

  deleteWebsite(id: number) {
    this.http.delete(`${environment.backendBaseUrl}/api/websites/${id}`)
      .subscribe({
        next: () => this.loadWebsites(),
        error: (err) => console.error('Error deleting website:', err)
      });
  }

  analyzeWebsite(id: number) {
    this.http.post(`${environment.backendBaseUrl}/api/analyze/${id}`, {})
      .subscribe({
        next: () => this.loadWebsites(),
        error: (err) => console.error('Error analyzing website:', err)
      });
  }
}
