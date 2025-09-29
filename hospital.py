from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector

class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1580x900+0+0")

        # VARIABLES
        self.NameOfTable = StringVar()
        self.Ref = StringVar()
        self.Dose = StringVar()
        self.NoOfTablets = StringVar()    
        self.Lot = StringVar()
        self.IssueDate = StringVar()
        self.ExpDate = StringVar()
        self.DailyDose = StringVar()
        self.SideEffect = StringVar()
        self.Furtherinfo = StringVar()
        self.BloodPressure = StringVar()
        self.Storage = StringVar()
        self.Medicine = StringVar()
        self.PatientId = StringVar()
        self.NHSNumber = StringVar()
        self.PatientName = StringVar()
        self.DateOfBirth = StringVar()
        self.PatientAddress = StringVar()

        Labeltitle = Label(self.root, bd=20, relief=RIDGE, text="HOSPITAL MANAGEMENT SYSTEM", fg="red", bg="white", font=("Times New Roman", 50, "bold"))
        Labeltitle.pack(side=TOP, fill=X)

        Dataframe = Frame(self.root, bd=20, relief=RIDGE)
        Dataframe.place(x=0, y=130, width=1470, height=1450)

        DataframeLeft = LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=10, font=("Times New Roman", 12, "bold"), text="Patient Information")
        DataframeLeft.place(x=0, y=5, width=980, height=359)

        DataframeRight = LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=10, font=("Times New Roman", 12, "bold"), text="Prescription")
        DataframeRight.place(x=990, y=5, width=439, height=359)

        Buttonframe = Frame(self.root, bd=20, relief=RIDGE)
        Buttonframe.place(x=0, y=530, width=1470, height=80)

        Detailframe = Frame(self.root, bd=20, relief=RIDGE)
        Detailframe.place(x=0, y=600, width=1470, height=300)

        # --patient information widgets (Labels + Entries, Combobox)--
        lblNameTablet = Label(DataframeLeft, text="Names of Tablet", font=("Times New Roman", 12, "bold"), padx=2, pady=6)
        lblNameTablet.grid(row=0, column=0)
        comNameTablet = ttk.Combobox(DataframeLeft, textvariable=self.NameOfTable, font=("Times New Roman", 12, "bold"), width=30)
        comNameTablet["values"] = ("Nice", "Corona Vaccine", "Acetaminophen", "Adderall", "Amlodipine", "Ativan")
        comNameTablet.grid(row=0, column=1)

        lblRef = Label(DataframeLeft, font=("arial", 12, "bold"), text="Reference No:", padx=2)
        lblRef.grid(row=1, column=0, sticky=W)
        txtRef = Entry(DataframeLeft, textvariable=self.Ref, font=("arial", 13, "bold"), width=35)
        txtRef.grid(row=1, column=1)

        lblDose = Label(DataframeLeft, font=("arial", 12, "bold"), text="Dose", padx=2, pady=4)
        lblDose.grid(row=2, column=0, sticky=W)
        txtDose = Entry(DataframeLeft, textvariable=self.Dose, font=("arial", 13, "bold"), width=35)
        txtDose.grid(row=2, column=1)

        lblNoOftablets = Label(DataframeLeft, font=("arial", 12, "bold"), text="No Of Tablets", padx=2, pady=6)
        lblNoOftablets.grid(row=3, column=0, sticky=W)
        txtNoOftablets = Entry(DataframeLeft, textvariable=self.NoOfTablets, font=("arial", 13, "bold"), width=35)
        txtNoOftablets.grid(row=3, column=1)

        lblLot = Label(DataframeLeft, font=("arial", 12, "bold"), text="Lot", padx=2, pady=6)
        lblLot.grid(row=4, column=0, sticky=W)
        txtLot = Entry(DataframeLeft, textvariable=self.Lot, font=("arial", 13, "bold"), width=35)
        txtLot.grid(row=4, column=1)

        lblissueDate = Label(DataframeLeft, font=("arial", 12, "bold"), text="Issue Date:", padx=2, pady=6)
        lblissueDate.grid(row=5, column=0, sticky=W)
        txtIssueDate = Entry(DataframeLeft, textvariable=self.IssueDate, font=("arial", 13, "bold"), width=35)
        txtIssueDate.grid(row=5, column=1)

        lblExpdate = Label(DataframeLeft, font=("arial", 12, "bold"), text="Exp Date:", padx=2, pady=6)
        lblExpdate.grid(row=6, column=0, sticky=W)
        txtExpDate = Entry(DataframeLeft, textvariable=self.ExpDate, font=("arial", 13, "bold"), width=35)
        txtExpDate.grid(row=6, column=1)

        lblDailyDose = Label(DataframeLeft, font=("arial", 12, "bold"), text="Daily Dose:", padx=2, pady=4)
        lblDailyDose.grid(row=7, column=0, sticky=W)
        txtDailyDose = Entry(DataframeLeft, textvariable=self.DailyDose, font=("arial", 13, "bold"), width=35)
        txtDailyDose.grid(row=7, column=1)

        lblSideEffect = Label(DataframeLeft, font=("arial", 12, "bold"), text="Side Effect:", padx=2, pady=6)
        lblSideEffect.grid(row=8, column=0, sticky=W)
        txtSideEffect = Entry(DataframeLeft, textvariable=self.SideEffect, font=("arial", 13, "bold"), width=35)
        txtSideEffect.grid(row=8, column=1)

        lblFurtherinfo = Label(DataframeLeft, font=("arial", 12, "bold"), text="Further Information", padx=2)
        lblFurtherinfo.grid(row=0, column=2, sticky=W)
        txtFurtherinfo = Entry(DataframeLeft, textvariable=self.Furtherinfo, font=("arial", 12, "bold"), width=35)
        txtFurtherinfo.grid(row=0, column=3)

        lblBloodPressure = Label(DataframeLeft, font=("arial", 12, "bold"), text="Blood Pressure", padx=2, pady=6)
        lblBloodPressure.grid(row=1, column=2, sticky=W)
        txtBloodPressure = Entry(DataframeLeft, textvariable=self.BloodPressure, font=("arial", 12, "bold"), width=35)
        txtBloodPressure.grid(row=1, column=3)

        lblStorage = Label(DataframeLeft, font=("arial", 12, "bold"), text="Storage Advice", padx=2, pady=6)
        lblStorage.grid(row=2, column=2, sticky=W)
        txtStorage = Entry(DataframeLeft, textvariable=self.Storage, font=("arial", 12, "bold"), width=35)
        txtStorage.grid(row=2, column=3)

        lblMedicine = Label(DataframeLeft, font=("arial", 12, "bold"), text="Medicine", padx=2, pady=6)
        lblMedicine.grid(row=3, column=2, sticky=W)
        txtMedicine = Entry(DataframeLeft, textvariable=self.Medicine, font=("arial", 12, "bold"), width=35)
        txtMedicine.grid(row=3, column=3)

        lblPatientId = Label(DataframeLeft, font=("arial", 12, "bold"), text="Patient Id", padx=2, pady=6)
        lblPatientId.grid(row=4, column=2, sticky=W)
        txtPatientId = Entry(DataframeLeft, textvariable=self.PatientId, font=("arial", 12, "bold"), width=35)
        txtPatientId.grid(row=4, column=3)

        lblNHSNumber = Label(DataframeLeft, font=("arial", 12, "bold"), text="NHS Number", padx=2, pady=6)
        lblNHSNumber.grid(row=6, column=2, sticky=W)
        txtNHSNumber = Entry(DataframeLeft, textvariable=self.NHSNumber, font=("arial", 12, "bold"), width=35)
        txtNHSNumber.grid(row=6, column=3)

        lblPatientname = Label(DataframeLeft, font=("arial", 12, "bold"), text="Patient Name", padx=2, pady=6)
        lblPatientname.grid(row=7, column=2, sticky=W)
        txtPatientname = Entry(DataframeLeft, textvariable=self.PatientName, font=("arial", 12, "bold"), width=35)
        txtPatientname.grid(row=7, column=3)

        lblDateOfBirth = Label(DataframeLeft, font=("arial", 12, "bold"), text="Date Of Birth", padx=2, pady=6)
        lblDateOfBirth.grid(row=5, column=2, sticky=W)
        txtDateOfBirth = Entry(DataframeLeft, textvariable=self.DateOfBirth, font=("arial", 12, "bold"), width=35)
        txtDateOfBirth.grid(row=5, column=3)

        lblPatientAddress = Label(DataframeLeft, font=("arial", 12, "bold"), text="Patient Address", padx=2, pady=6)
        lblPatientAddress.grid(row=8, column=2, sticky=W)
        txtPatientAddress = Entry(DataframeLeft, textvariable=self.PatientAddress, font=("arial", 12, "bold"), width=35)
        txtPatientAddress.grid(row=8, column=3)

        # DataframeRight - Prescription Textbox
        self.txtPrescription = Text(DataframeRight, font=("arial", 12, "bold"), width=57, height=30, padx=0, pady=9)
        self.txtPrescription.grid(row=0, column=0)

        # Buttons
        btnPrescription = Button(Buttonframe, text="Prescription", font=("arial", 12, "bold"), width=23, height=2, command=self.iPrescriptionData)
        btnPrescription.grid(row=0, column=0, padx=2, pady=2)

        btnPrescriptionData = Button(Buttonframe, text="Prescription Data", font=("arial", 12, "bold"), width=28, height=2, command=self.fetch_data)
        btnPrescriptionData.grid(row=0, column=1, padx=2, pady=2)

        btnUpdate = Button(Buttonframe, text="Update", font=("arial", 12, "bold"), width=38, height=2, command=self.update_data)
        btnUpdate.grid(row=0, column=2, padx=2, pady=2)

        btnDelete = Button(Buttonframe, text="Delete", font=("arial", 12, "bold"), width=33, height=2, command=self.delete_data)
        btnDelete.grid(row=0, column=3, padx=2, pady=2)

        btnClear = Button(Buttonframe, text="Clear", font=("arial", 12, "bold"), width=23, height=2, command=self.clear)
        btnClear.grid(row=0, column=4, padx=2, pady=2)

        btnExit = Button(Buttonframe, text="Exit", font=("arial", 12, "bold"), width=26, height=2, command=self.exit)
        btnExit.grid(row=0, column=5, padx=2, pady=2)

        # Scrollbars and Table
        Scroll_x = ttk.Scrollbar(Detailframe, orient=HORIZONTAL)
        Scroll_y = ttk.Scrollbar(Detailframe, orient=VERTICAL)

        self.Hospital_table = ttk.Treeview(
            Detailframe,
            columns=("NameTable", "Ref", "Dose", "No Of Tablets", "Lot", "Issue Date", "Exp Date",
                     "Daily Dose", "StorageAdvice", "Medicine", "PatientId", "NHS Number", "Patient Name", "Date Of Birth", "Patient Address"),
            xscrollcommand=Scroll_x.set,
            yscrollcommand=Scroll_y.set
        )

        Scroll_x.pack(side=BOTTOM, fill=X)
        Scroll_y.pack(side=RIGHT, fill=Y)

        Scroll_x.config(command=self.Hospital_table.xview)
        Scroll_y.config(command=self.Hospital_table.yview)

        # Headings
        self.Hospital_table.heading("NameTable", text="Name Of Table")
        self.Hospital_table.heading("Ref", text="Reference No")
        self.Hospital_table.heading("Dose", text="Dose")
        self.Hospital_table.heading("No Of Tablets", text="No Of Tablets")
        self.Hospital_table.heading("Lot", text="Lot")
        self.Hospital_table.heading("Issue Date", text="Issue Date")
        self.Hospital_table.heading("Exp Date", text="Exp Date")
        self.Hospital_table.heading("Daily Dose", text="Daily Dose")
        self.Hospital_table.heading("StorageAdvice", text="Storage")
        self.Hospital_table.heading("Medicine", text="Medicine")
        self.Hospital_table.heading("PatientId", text="PatientId")
        self.Hospital_table.heading("NHS Number", text="NHS Number")
        self.Hospital_table.heading("Patient Name", text="Patient Name")
        self.Hospital_table.heading("Date Of Birth", text="Date Of Birth")
        self.Hospital_table.heading("Patient Address", text="Patient Address")

        self.Hospital_table["show"] = "headings"

        # Column widths
        self.Hospital_table.column("NameTable", width=120)
        self.Hospital_table.column("Ref", width=120)
        self.Hospital_table.column("Dose", width=100)
        self.Hospital_table.column("No Of Tablets", width=120)
        self.Hospital_table.column("Lot", width=100)
        self.Hospital_table.column("Issue Date", width=120)
        self.Hospital_table.column("Exp Date", width=120)
        self.Hospital_table.column("Daily Dose", width=120)
        self.Hospital_table.column("StorageAdvice", width=120)
        self.Hospital_table.column("Medicine", width=120)
        self.Hospital_table.column("PatientId", width=120)
        self.Hospital_table.column("NHS Number", width=120)
        self.Hospital_table.column("Patient Name", width=150)
        self.Hospital_table.column("Date Of Birth", width=120)
        self.Hospital_table.column("Patient Address", width=200)

        self.Hospital_table.pack(fill=BOTH, expand=1)

    # Methods for functionalities

    def iPrescriptionData(self):
        print("Reached iPrescriptionData")
        if self.NameOfTable.get() == "" or self.Ref.get() == "":
            messagebox.showerror("Error", "Name of Tablet and Reference No are required")
            return
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="Bhavishya@2005", database="Data")
            my_cursor = conn.cursor()

            sql = """INSERT INTO hospital (
                `Name Of Tablets`, `Refrence No`, `Dose`, `No Of Tablets`, `Lot`, `Issue Date`, `Exp Date`,
                `Daily Dose`, `Storage`, `Medicine`, `PatientId`, `NHS Number`, `Paitient Name`, `Date Of Birth`, `Address`
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

            values = (
                self.NameOfTable.get(), self.Ref.get(), self.Dose.get(), self.NoOfTablets.get(),
                self.Lot.get(), self.IssueDate.get(), self.ExpDate.get(), self.DailyDose.get(),
                self.Storage.get(), self.Medicine.get(), self.PatientId.get(), self.NHSNumber.get(),
                self.PatientName.get(), self.DateOfBirth.get(), self.PatientAddress.get()
            )

            my_cursor.execute(sql, values)
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Record has been inserted")
            self.fetch_data()  # Refresh table after insert
        except Exception as e:
            messagebox.showerror("Error", f"Error due to: {str(e)}")

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="Bhavishya@2005", database="Data")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM hospital")
            rows = my_cursor.fetchall()
            if rows:
                self.Hospital_table.delete(*self.Hospital_table.get_children())
                for row in rows:
                    self.Hospital_table.insert('', END, values=row)
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching  {str(e)}")
            
    def update_data(self):
        if self.Ref.get() == "":
            messagebox.showerror("Error", "Reference No is required for update")
            return
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="Bhavishya@2005", database="Data"
            )
            my_cursor = conn.cursor()

            sql = """UPDATE hospital SET 
                `Name Of Tablets`=%s, `Dose`=%s, `No Of Tablets`=%s, `Lot`=%s, 
                `Issue Date`=%s, `Exp Date`=%s, `Daily Dose`=%s, `Storage`=%s, 
                `NHS Number`=%s, `Paitient Name`=%s, `Date Of Birth`=%s, 
                `Address`=%s, `Medicine`=%s, `PatientId`=%s
                WHERE `Refrence No`=%s"""

            values = (
                self.NameOfTable.get(), self.Dose.get(), self.NoOfTablets.get(),
                self.Lot.get(), self.IssueDate.get(), self.ExpDate.get(), self.DailyDose.get(),
                self.Storage.get(), self.NHSNumber.get(), self.PatientName.get(),
                self.DateOfBirth.get(), self.PatientAddress.get(), self.Medicine.get(),
                self.PatientId.get(), self.Ref.get()
            )

            my_cursor.execute(sql, values)
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Record updated successfully")
            self.fetch_data()
        except Exception as e:
            messagebox.showerror("Error", f"Update failed: {str(e)}")


    def delete_data(self):
        if self.Ref.get() == "":
            messagebox.showerror("Error", "Reference No is required to delete")
            return
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="Bhavishya@2005", database="Data"
            )
            my_cursor = conn.cursor()
            sql = "DELETE FROM hospital WHERE `Refrence No`=%s"
            value = (self.Ref.get(),)
            my_cursor.execute(sql, value)
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Record deleted successfully")
            self.fetch_data()
        except Exception as e:
            messagebox.showerror("Error", f"Delete failed: {str(e)}")


    def clear(self):
        self.NameOfTable.set("")
        self.Ref.set("")
        self.Dose.set("")
        self.NoOfTablets.set("")
        self.Lot.set("")
        self.IssueDate.set("")
        self.ExpDate.set("")
        self.DailyDose.set("")
        self.SideEffect.set("")
        self.Furtherinfo.set("")
        self.BloodPressure.set("")
        self.Storage.set("")
        self.Medicine.set("")
        self.PatientId.set("")
        self.NHSNumber.set("")
        self.PatientName.set("")
        self.DateOfBirth.set("")
        self.PatientAddress.set("")
        self.txtPrescription.delete(1.0, END)

    def exit(self):
        self.root.destroy()

if __name__ == "__main__":
    root = Tk()
    app = Hospital(root)
    root.mainloop()