//
//  JobCapture+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias JobCaptureCoreDataPropertiesSet = NSSet

extension JobCapture {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<JobCapture> {
        return NSFetchRequest<JobCapture>(entityName: "JobCapture")
    }

    @NSManaged public var accessCode: String?
    @NSManaged public var coverImage: String?
    @NSManaged public var date: Date?
    @NSManaged public var enableSync: Bool
    @NSManaged public var expiresAt: Date?
    @NSManaged public var identifier: String?
    @NSManaged public var labels: Data?
    @NSManaged public var lastModifiedDateFromLastRefresh: Date?
    @NSManaged public var logoUrl: String?
    @NSManaged public var metaContactPhone: String?
    @NSManaged public var metaLabId: String?
    @NSManaged public var metaLabName: String?
    @NSManaged public var metaStudioEmail: String?
    @NSManaged public var metaStudioId: String?
    @NSManaged public var metaStudioLogo: String?
    @NSManaged public var metaStudioName: String?
    @NSManaged public var name: String?
    @NSManaged public var reportingCode: String?
    @NSManaged public var status: String?
    @NSManaged public var studioId: String?
    @NSManaged public var studioName: String?
    @NSManaged public var type: String?
    @NSManaged public var localSubjectList: NSSet?
    @NSManaged public var moveImageList: NSSet?
    @NSManaged public var ownerList: NSSet?
    @NSManaged public var subjectList: NSSet?

}

// MARK: Generated accessors for localSubjectList
extension JobCapture {

    @objc(addLocalSubjectListObject:)
    @NSManaged public func addToLocalSubjectList(_ value: CDSubject)

    @objc(removeLocalSubjectListObject:)
    @NSManaged public func removeFromLocalSubjectList(_ value: CDSubject)

    @objc(addLocalSubjectList:)
    @NSManaged public func addToLocalSubjectList(_ values: NSSet)

    @objc(removeLocalSubjectList:)
    @NSManaged public func removeFromLocalSubjectList(_ values: NSSet)

}

// MARK: Generated accessors for moveImageList
extension JobCapture {

    @objc(addMoveImageListObject:)
    @NSManaged public func addToMoveImageList(_ value: CDMovedImage)

    @objc(removeMoveImageListObject:)
    @NSManaged public func removeFromMoveImageList(_ value: CDMovedImage)

    @objc(addMoveImageList:)
    @NSManaged public func addToMoveImageList(_ values: NSSet)

    @objc(removeMoveImageList:)
    @NSManaged public func removeFromMoveImageList(_ values: NSSet)

}

// MARK: Generated accessors for ownerList
extension JobCapture {

    @objc(addOwnerListObject:)
    @NSManaged public func addToOwnerList(_ value: CDUser)

    @objc(removeOwnerListObject:)
    @NSManaged public func removeFromOwnerList(_ value: CDUser)

    @objc(addOwnerList:)
    @NSManaged public func addToOwnerList(_ values: NSSet)

    @objc(removeOwnerList:)
    @NSManaged public func removeFromOwnerList(_ values: NSSet)

}

// MARK: Generated accessors for subjectList
extension JobCapture {

    @objc(addSubjectListObject:)
    @NSManaged public func addToSubjectList(_ value: CDSubject)

    @objc(removeSubjectListObject:)
    @NSManaged public func removeFromSubjectList(_ value: CDSubject)

    @objc(addSubjectList:)
    @NSManaged public func addToSubjectList(_ values: NSSet)

    @objc(removeSubjectList:)
    @NSManaged public func removeFromSubjectList(_ values: NSSet)

}

extension JobCapture : Identifiable {

}
