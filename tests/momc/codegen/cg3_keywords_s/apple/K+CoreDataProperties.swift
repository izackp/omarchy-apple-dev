//
//  K+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias KCoreDataPropertiesSet = NSSet

extension K {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<K> {
        return NSFetchRequest<K>(entityName: "K")
    }

    @NSManaged public var class: String?
    @NSManaged public var default: String?
    @NSManaged public var in: String?
    @NSManaged public var init: String?
    @NSManaged public var self: String?
    @NSManaged public var Self: String?
    @NSManaged public var for: String?
    @NSManaged public var let: String?
    @NSManaged public var var: String?
    @NSManaged public var func: String?
    @NSManaged public var type: String?
    @NSManaged public var protocol: String?
    @NSManaged public var extension: String?
    @NSManaged public var operator: String?
    @NSManaged public var associatedtype: String?
    @NSManaged public var Type: String?
    @NSManaged public var super: String?
    @NSManaged public var nil: String?
    @NSManaged public var true: String?
    @NSManaged public var internal: String?
    @NSManaged public var public: String?
    @NSManaged public var id: String?
    @NSManaged public var new: String?
    @NSManaged public var copy: String?
    @NSManaged public var int: String?
    @NSManaged public var double: String?
    @NSManaged public var BOOL: String?
    @NSManaged public var operator: String?

}

extension K : Identifiable {

}
