//
//  Studio+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias StudioCoreDataPropertiesSet = NSSet

extension Studio {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Studio> {
        return NSFetchRequest<Studio>(entityName: "Studio")
    }

    @NSManaged public var email: String?
    @NSManaged public var identifier: String?
    @NSManaged public var logoUrl: String?
    @NSManaged public var name: String?
    @NSManaged public var phone: String?
    @NSManaged public var user: User?

}

extension Studio : Identifiable {

}
