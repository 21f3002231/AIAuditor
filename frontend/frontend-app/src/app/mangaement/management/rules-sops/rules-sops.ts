import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { environment } from '../../../../environments/environment';

@Component({
  selector: 'app-rules-sops',
  standalone: true,
  templateUrl: './rules-sops.html',
  styleUrls: ['./rules-sops.css'],
  imports: [CommonModule, FormsModule, HttpClientModule],
})
export class RulesSops {
  rules: any[] = [];
  sops: any[] = [];
  newRule = '';
  sopFile: File | null = null;

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadData();
  }

  /** Load both rules and SOPs from backend */
  loadData() {
    this.http.get<any>(`${environment.backendBaseUrl}/api/rules`)
      .subscribe({
        next: (res) => {
          console.log('Loaded data:', res);
          this.rules = res.rules || [];
          this.sops = res.sops || [];
        },
        error: (err) => console.error('Error loading data:', err)
      });
  }

  /** Add a new rule */
  addRule() {
    if (!this.newRule) return;
    this.http.post<any>(`${environment.backendBaseUrl}/api/rules`, { rule: this.newRule })
      .subscribe({
        next: (res) => {
          console.log('Rule added:', res);
          this.newRule = '';
          this.loadData();
        },
        error: (err) => console.error('Error adding rule:', err)
      });
  }

  /** Delete a rule */
  deleteRule(id: number) {
    this.http.delete(`${environment.backendBaseUrl}/api/rules/${id}`)
      .subscribe({
        next: () => this.loadData(),
        error: (err) => console.error('Error deleting rule:', err)
      });
  }

  /** Handle file selection */
  onFileChange(event: any) {
    this.sopFile = event.target.files[0];
  }

  /** Upload SOP file */
  uploadSOP() {
    if (!this.sopFile) return;
    const formData = new FormData();
    formData.append('sop_file', this.sopFile);
    this.http.post(`${environment.backendBaseUrl}/api/sop/upload`, formData)
      .subscribe({
        next: (res) => {
          console.log('SOP uploaded:', res);
          this.sopFile = null;
          this.loadData();
        },
        error: (err) => console.error('Error uploading SOP:', err)
      });
  }
}
