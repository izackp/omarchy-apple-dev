//
//  CDSubject+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias CDSubjectCoreDataPropertiesSet = NSSet

extension CDSubject {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<CDSubject> {
        return NSFetchRequest<CDSubject>(entityName: "Subject")
    }

    @NSManaged public var absent: Bool
    @NSManaged public var accessId: String?
    @NSManaged public var addedBy: String?
    @NSManaged public var apCreditCents: Int32
    @NSManaged public var clientMarker: String?
    @NSManaged public var coach: String?
    @NSManaged public var createdAt: Date?
    @NSManaged public var department: String?
    @NSManaged public var division: String?
    @NSManaged public var email: String?
    @NSManaged public var email2: String?
    @NSManaged public var email3: String?
    @NSManaged public var event: String?
    @NSManaged public var firstName: String?
    @NSManaged public var grade: String?
    @NSManaged public var hasAdvancePay: Bool
    @NSManaged public var hidden: Bool
    @NSManaged public var homeRoom: String?
    @NSManaged public var identifier: String?
    @NSManaged public var instructor: String?
    @NSManaged public var isDirty: Bool
    @NSManaged public var jobId: String?
    @NSManaged public var lastName: String?
    @NSManaged public var lastUploadError: String?
    @NSManaged public var league: String?
    @NSManaged public var numPhotosToUpload: Int32
    @NSManaged public var organization: String?
    @NSManaged public var other: String?
    @NSManaged public var other2: String?
    @NSManaged public var other3: String?
    @NSManaged public var period: NSNumber?
    @NSManaged public var phone: String?
    @NSManaged public var position: String?
    @NSManaged public var school: String?
    @NSManaged public var sessionEnd: Date?
    @NSManaged public var sessionPhotoFileName: String?
    @NSManaged public var sessionPhotoUrl: String?
    @NSManaged public var sessionStart: Date?
    @NSManaged public var sizePhotosToUpload: Int64
    @NSManaged public var sportType: String?
    @NSManaged public var studentId: String?
    @NSManaged public var subjectId: String?
    @NSManaged public var teacher: String?
    @NSManaged public var teacherName: String?
    @NSManaged public var team: String?
    @NSManaged public var track: String?
    @NSManaged public var updatedAt: Date?
    @NSManaged public var uploadIndividually: Bool
    @NSManaged public var cachedPhoto: CDLocalImage?
    @NSManaged public var job: JobCapture?
    @NSManaged public var jobAsLocal: JobCapture?
    @NSManaged public var movedImage: CDMovedImage?

}

extension CDSubject : Identifiable {

}
